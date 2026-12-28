"""US8908284B2/embodiment-4: zoom lens, 17 elements, 16.48 to 117.7 mm, f/3.6 to 5.88. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d16, d22, d25, d31, d35
    1: (16.48, 3.6, 39.65, 1.2, 23.64, 4.83, 3.83, 1.8, 6.36, 12.83, 0.517075),
    2: (51.87, 5.3, 14.75, 23.53, 6.53, 5.51, 3.14, 3.7, 4.46, 31.41, 0.546869),
    3: (117.7, 5.88, 6.62, 42.9, 0.7, 6.88, 1.77, 4.96, 3.2, 41.68, 0.534746),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.03167e-05, -1.86815e-08, -3.15213e-11, 0.0),
    30: (0.0, 1.14172e-05, -5.62724e-09, 5.10164e-09, -2.89528e-11),
}  # fmt: skip


def rows(d5, d12, d14, d16, d22, d25, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.535, 2.0, (1.90366, 31.3)),  # 1
        (47.541, 6.87, (1.497, 81.5)),
        (293.619, 0.15, None),
        (50.546, 5.91, (1.60311, 60.6)),
        (367.087, d5, None),  # 5
        (196.599, 1.2, (1.83481, 42.7)),
        (14.115, 7.0, None),
        (-41.713, 0.9, (1.804, 46.6)),
        (49.783, 0.18, None),
        (31.814, 4.08, (1.92286, 20.9)),  # 10
        (-59.109, 0.85, (1.883, 40.8)),
        (209.378, d12, None),
        (48.273, 1.52, (1.804, 46.6)),
        (-189.903, d14, None),
        (-52.507, 0.8, (1.8, 29.8)),  # 15
        (127.536, d16, None),
        (18.314, 4.0, (1.58313, 59.4)),
        (-108.197, 1.5, None),
        (0.0, 1.5, None),  # 19: stop
        (20.155, 0.9, (1.84666, 23.8)),  # 20
        (11.906, 4.89, (1.48749, 70.2)),
        (-55.753, d22, None),
        (95.754, 0.7, (1.883, 40.8)),
        (12.537, 2.13, (1.80518, 25.4)),
        (26.077, d25, None),  # 25
        (20.826, 2.9, (1.57099, 50.8)),
        (-83.36, 1.42, None),
        (-18.585, 3.42, (1.68893, 31.1)),
        (-12.126, 0.73, None),
        (-10.882, 1.4, (1.85135, 40.1)),  # 30
        (-41.506, d31, None),
        (0.0, 1.21, (1.51633, 64.1)),
        (0.0, 1.1, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d35, None),  # 35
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
