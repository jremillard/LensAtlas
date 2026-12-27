"""US10185131B2/example-4: zoom lens, 9 elements, 14.27 to 41.18 mm, f/3.55 to 5.96. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18
    1: (14.27, 3.55, 41.7, 16.74, 4.74, 2.21),
    2: (24.24, 4.61, None, 6.21, 3.87, 9.35),
    3: (41.18, 5.96, None, 0.7, 1.85, 23.6),
}

ASPHERES = {  # surface: K, A4, A6
    7: (-0.355, -7.41084e-05, -1.24732e-07),
    8: (0.0, 9.61924e-05, 0.0),
    13: (0.0, 1.66347e-04, 1.7032e-05),
    14: (0.0, 6.32014e-05, 1.17813e-05),
    15: (0.0, 7.21867e-05, 1.64539e-06),
    18: (0.0, -4.12494e-05, 1.00733e-07),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (91.218, 0.9, (1.83481, 42.71)),  # 1
        (12.968, 3.94, None),
        (-46.843, 0.8, (1.744, 44.78)),
        (-175.156, 0.3, None),
        (21.108, 2.23, (1.84666, 23.78)),  # 5
        (52.526, d6, None),
        (11.043, 3.28, (1.7432, 49.34)),
        (-34.008, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (45.295, 0.8, (1.90366, 31.32)),  # 10
        (6.269, 2.67, (1.497, 81.61)),
        (23.223, 0.7, None),
        (-40.0, 1.37, (1.55332, 71.68)),
        (-10.491, d14, None),
        (-18.748, 2.28, (1.63493, 23.9)),  # 15
        (-11.691, 2.43, None),
        (-7.378, 1.0, (1.53071, 55.69)),
        (-36.701, d18, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 2.1, None),  # 20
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
