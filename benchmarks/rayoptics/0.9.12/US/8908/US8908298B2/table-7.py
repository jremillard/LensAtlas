"""US8908298B2/table-7: zoom lens, 11 elements, 18.5 to 67.98 mm, f/4.1 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d17, d20
    1: (18.5, 4.1, 38.8, 2.5, 25.242, 10.581, 39.407974),
    2: (34.99, 4.9, 21.8, 22.814, 10.177, 4.746, 57.404604),
    3: (67.98, 6.1, 11.6, 46.632, 2.0, 2.955, 79.43495),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.691e-05, -2.846e-08, 2.941e-11),
    18: (0.0, -7.344e-05, -2.429e-07, -1.843e-09),
}  # fmt: skip


def rows(d3, d11, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.618, 2.0, (1.80518, 25.4)),  # 1
        (51.962, 6.496, (1.6968, 55.5)),
        (527.075, d3, None),
        (384.913, 1.3, (1.7725, 49.6)),
        (14.5, 4.648, None),  # 5
        (59.867, 1.2, (1.7725, 49.6)),
        (20.347, 1.986, None),
        (21.336, 4.19, (1.84666, 23.8)),
        (182.135, 4.215, None),
        (-34.291, 1.1, (1.7725, 49.6)),  # 10
        (-102.839, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (22.972, 2.825, (1.48749, 70.2)),
        (-35.076, 3.799, None),
        (33.319, 5.0, (1.48749, 70.2)),  # 15
        (-15.587, 1.0, (1.845, 40.9)),
        (135.438, d17, None),
        (-25.5, 5.314, (1.48749, 70.4)),
        (-11.278, 1.2, (1.805, 25.4)),
        (-13.128, d20, None),  # 20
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
