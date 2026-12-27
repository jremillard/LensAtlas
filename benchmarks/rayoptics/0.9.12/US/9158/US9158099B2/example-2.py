"""US9158099B2/example-2: zoom lens, 12 elements, 4.55 to 104.86 mm, f/3.03 to 6.64. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d6, d12, d20, d22, d24
    1: (4.55, 3.03, 0.25, 18.54, 1.92, 1.77, 4.83),
    2: (21.86, 5.09, 11.03, 5.7, 5.0, 8.63, 3.05),
    3: (104.86, 6.64, 22.62, 0.1, 4.45, 14.67, 1.0),
}

ASPHERES = {  # surface: K, A4, A6
    9: (0.0, 1.57145e-04, 4.11375e-06),
    12: (0.0, 1.76543e-04, 2.42062e-06),
    14: (0.0, -3.04061e-04, 2.75626e-06),
    15: (0.0, 6.78578e-04, 2.819e-06),
    24: (0.0, 2.19744e-04, -2.04406e-06),
}  # fmt: skip


def rows(d6, d12, d20, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.567, 0.8, (1.90366, 31.32)),  # 1
        (22.034, 0.1, None),
        (21.741, 3.27, (1.497, 81.54)),
        (-192.34, 0.1, None),
        (20.25, 2.12, (1.497, 81.54)),  # 5
        (59.103, d6, None),
        (58.251, 0.4, (2.001, 29.13)),
        (7.218, 2.61, None),
        (-8.657, 0.5, (1.72903, 54.04)),
        (14.174, 0.1, None),  # 10
        (12.028, 1.54, (2.103, 18.05)),
        (-439.898, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (5.858, 2.23, (1.59201, 67.02)),
        (-23.759, 0.21, None),  # 15
        (12.131, 1.65, (1.57135, 52.95)),
        (-22.447, 0.3, (1.91082, 35.25)),
        (4.526, 0.14, None),
        (4.919, 1.96, (1.5311, 55.91)),
        (-9.008, d20, None),  # 20
        (-39.25, 0.4, (1.72916, 54.68)),
        (6.719, d22, None),
        (106.839, 2.0, (1.72903, 54.04)),
        (-11.187, d24, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
print(json.dumps(out))
