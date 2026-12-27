"""US8908298B2/table-11: zoom lens, 17 elements, 16.48 to 67.9 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d22, d25, d30
    1: (16.48, 4.1, 3.1, 15.25, 2.35, 18.25, 43.026112),
    2: (34.99, 4.1, 6.588, 4.713, 13.393, 7.207, 59.312023),
    3: (67.9, 4.1, 36.002, 2.1, 18.419, 2.18, 70.653984),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.044e-05, -7.446e-08, 2.799e-10, -6.811e-13),
    21: (0.0, -1.28e-05, 3.282e-10, 0.0, 0.0),
    27: (0.0, -1.422e-06, 4.702e-09, -7.839e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d22, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (681.184, 1.8, (1.84666, 23.8)),  # 1
        (123.356, 4.977, (1.6968, 55.5)),
        (-1150.833, 0.1, None),
        (57.158, 3.702, (1.72916, 54.7)),
        (129.446, d5, None),  # 5
        (62.744, 0.08, (1.527, 43.7)),
        (49.96, 1.2, (1.883, 40.8)),
        (14.0, 6.951, None),
        (-34.033, 1.2, (1.83481, 42.7)),
        (27.582, 0.201, None),  # 10
        (25.564, 7.335, (1.64524, 33.5)),
        (-21.922, 2.373, None),
        (-24.993, 1.0, (1.80061, 47)),
        (-154.434, d14, None),
        (0.0, 0.007, None),  # 15: stop
        (68.863, 1.159, (1.497, 81.6)),
        (84.777, 0.104, None),
        (26.154, 1.0, (1.84699, 23.8)),
        (18.248, 6.939, (1.48749, 70.2)),
        (-105.82, 0.148, None),  # 20
        (33.129, 4.871, (1.59198, 40.9)),
        (-53.42, d22, None),
        (-47.539, 3.46, (1.847, 23.8)),
        (-16.082, 1.0, (1.80241, 46.6)),
        (42.956, d25, None),  # 25
        (83.795, 5.074, (1.497, 81.6)),
        (-24.969, 0.1, None),
        (82.991, 6.933, (1.497, 81.6)),
        (-18.08, 1.1, (1.84699, 25.4)),
        (-57.049, d30, None),  # 30
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
