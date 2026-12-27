"""US9432586B2/embodiment-2: zoom lens, 9 elements, 14.49 to 40.537 mm, f/3.64 to 5.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4902, 3.64036, 39.9416, 21.2532, 1.7859, 8.7725, 14.204603),
    2: (24.2365, 5.20117, None, 8.4036, 4.6091, 13.7459, 14.196341),
    3: (40.5374, 5.82518, None, 0.8724, 8.2329, 22.7068, 14.213068),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -3.05232e-05, 6.20133e-06, -2.88868e-07, 6.0448e-09),
    8: (0.0, 1.49733e-05, 6.70981e-06, -3.36836e-07, 7.25149e-09),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.4892, 0.8, (1.8061, 33.3)),  # 1
        (11.3208, 4.7009, None),
        (-62.6101, 0.7, (1.5168, 64.2)),
        (19.2939, 1.0931, None),
        (16.486, 2.0305, (1.84666, 23.8)),  # 5
        (32.5387, d6, None),
        (13.4826, 1.981, (1.80755, 40.9)),
        (-106.7295, 1.0225, None),
        (0.0, 2.1891, None),  # 9: stop
        (-24.0785, 0.5, (1.8061, 33.3)),  # 10
        (8.7313, 2.8539, (1.56384, 60.8)),
        (-14.3123, 1.0, None),
        (33.2664, 1.5, (1.71295, 55.3)),
        (-138.9858, d14, None),
        (-92.6771, 0.6, (1.6168, 39.5)),  # 15
        (14.064, d16, None),
        (59.1345, 3.572, (1.76411, 46.5)),
        (-49.6641, d18, None),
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
