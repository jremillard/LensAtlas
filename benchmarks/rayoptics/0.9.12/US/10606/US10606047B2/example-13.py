"""US10606047B2/example-13: zoom lens, 18 elements, 16.4 to 34 mm, f/2.87 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d23, d31
    1: (16.4, 2.87, 53.8, 25.6, 3.0, 12.0, 28.666),
    2: (23.5, 2.85, None, 11.405, 8.714, 6.408, 36.898),
    3: (34.0, 2.9, None, 2.0, 11.658, 1.2, 51.921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.0535e-06, -2.11331e-09, -6.68909e-12, 8.48966e-15),
    2: (-1.0, 1.45018e-05, -7.42095e-09, 1.15879e-10, -4.19276e-13),
    3: (0.0, -1.74349e-06, 2.25437e-09, 1.8784e-11, -1.7357e-13),
    23: (0.0, -1.8897e-06, 2.6444e-09, -8.43108e-12, 3.31091e-14),
    31: (0.0, 1.40217e-05, 4.02684e-09, 2.45025e-11, -1.1873e-14),
}  # fmt: skip


def rows(d8, d16, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (74.9892, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 13.914, None),
        (-200.0, 1.7, (1.7669, 46.9)),
        (74.41837, 3.254, None),
        (-113.97279, 1.7, (1.497, 81.7)),  # 5
        (51.25758, 1.218, None),
        (48.46513, 5.22, (1.7552, 27.6)),
        (-196.30825, d8, None),
        (51.66521, 3.926, (1.64769, 33.7)),
        (-186.59307, 0.1, None),  # 10
        (53.65429, 1.0, (1.84666, 23.8)),
        (20.79244, 4.835, (1.60342, 38)),
        (64.81668, 5.699, None),
        (39.17548, 6.856, (1.497, 81.7)),
        (-37.89813, 1.4, (1.84666, 23.8)),  # 15
        (-61.5166, d16, None),
        (0.0, 3.263, None),  # 17: stop
        (-44.13789, 1.3, (1.90366, 31.3)),
        (70.52747, 4.187, (1.84666, 23.8)),
        (-53.20362, 1.5, None),  # 20
        (-87.8335, 1.3, (1.804, 46.6)),
        (30.11849, 3.688, (1.80518, 25.4)),
        (116.01616, d23, None),
        (33.04611, 7.402, (1.497, 81.7)),
        (-46.18687, 0.1, None),  # 25
        (45.89714, 8.06, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (186.58716, 0.5, None),
        (75.28743, 5.93, (1.497, 81.7)),
        (-60.0, 2.0, (1.8061, 41)),  # 30
        (605.984, d31, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
