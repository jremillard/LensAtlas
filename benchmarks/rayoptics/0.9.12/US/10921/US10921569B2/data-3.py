"""US10921569B2/data-3: zoom lens, 13 elements, 9.06 to 35 mm, f/1.65 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d17, d19, d21, d25
    1: (9.06, 1.65, 0.4, 12.8, 7.86, 4.63, 4.3, 4.66),
    2: (17.81, 2.3, 6.43, 5.07, 5.41, 6.68, 6.11, 9.48),
    3: (35.0, 2.68, 13.85, 0.6, 5.54, 7.06, 12.22, 12.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.4841e-07, 4.26662e-09, -8.01526e-12),
    5: (0.0, -1.27466e-05, -2.09736e-07, -2.72685e-09),
    13: (0.0, -3.00819e-05, -1.35667e-07, 2.21571e-09),
    14: (0.0, 3.77114e-05, -2.02472e-07, 2.36473e-09),
    21: (0.0, 1.4799e-05, 1.90732e-07, -3.40402e-10),
    24: (0.0, -5.1265e-05, 1.93088e-07, -9.34658e-10),
}  # fmt: skip


def rows(d3, d11, d17, d19, d21, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.192, 0.7, (1.98738, 16.4)),  # 1
        (22.438, 4.4, (1.80139, 45.5)),
        (357.283, d3, None),
        (45.306, 0.6, (1.85135, 40.1)),
        (8.785, 4.45, None),  # 5
        (-19.311, 0.45, (1.83481, 42.7)),
        (63.061, 0.05, None),
        (27.583, 1.9, (2.00272, 19.3)),
        (-32.364, 0.85, None),
        (-13.705, 0.4, (1.804, 46.6)),  # 10
        (-55.531, d11, None),
        (0.0, 0.25, None),  # 12: stop
        (17.673, 3.1, (1.76802, 49.2)),
        (-35.987, 0.05, None),
        (16.538, 2.45, (1.7725, 49.6)),  # 15
        (-267.485, 0.5, (1.85478, 24.8)),
        (11.747, d17, None),
        (28.26, 2.0, (1.59282, 68.6)),
        (-62.418, d19, None),
        (241.562, 1.6, (1.59201, 67)),  # 20
        (-39.107, d21, None),
        (-60.711, 0.55, (1.89286, 20.4)),
        (61.094, 0.05, None),
        (15.973, 2.2, (1.76802, 49.2)),
        (42.476, d25, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.88, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
print(json.dumps(out))
