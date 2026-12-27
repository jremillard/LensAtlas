"""US8630045B2/example-6: zoom lens, 17 elements, 4.07 to 79.46 mm, f/1.66 to 2.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d25, d32
    1: (4.07, 1.66, 0.9, 45.45, 12.46, 6.82),
    2: (79.46, 2.88, 44.76, 1.59, 12.59, 6.69),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    22: (-0.01149123, 1.1550823e-04, -6.7184844e-06, -6.0432039e-06, 6.2240179e-07, 1.682842e-07, -3.5332754e-08, 1.7490082e-09, 2.9543259e-11),
    23: (0.00067816, 1.3910978e-04, -1.7984312e-06, 1.0013732e-06, -5.1482595e-07, 5.6552448e-08, 3.8484238e-08, -8.4757381e-09, 5.0041292e-10),
}  # fmt: skip


def rows(d8, d15, d25, d32):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-322.585, 2.0, (1.805181, 25.42)),  # 1
        (80.8768, 5.92, None),
        (1009.7182, 6.3, (1.48749, 70.23)),
        (-84.3103, 0.1, None),
        (88.5025, 6.5, (1.496999, 81.54)),  # 5
        (-279.8801, 0.1, None),
        (45.9429, 6.0, (1.754999, 52.32)),
        (234.9593, d8, None),
        (56.7001, 0.85, (1.882997, 40.76)),
        (8.7015, 4.5, None),  # 10
        (-28.6757, 0.7, (1.834807, 42.71)),
        (44.476, 0.2, None),
        (18.3892, 4.81, (1.805181, 25.42)),
        (-17.3314, 0.8, (1.834807, 42.71)),
        (375.2044, d15, None),  # 15
        (0.0, 3.5, None),  # 16: stop
        (45.7184, 0.81, (1.805181, 25.42)),
        (13.2809, 3.0, (1.92286, 20.88)),
        (45.9938, 2.5, None),
        (92.5283, 1.0, (1.92286, 18.9)),  # 20
        (33.3587, 0.8, None),
        (23.2017, 4.0, (1.69098, 52.97)),
        (-32.7215, 2.5, None),
        (-24.4779, 0.8, (1.712995, 53.87)),
        (205.5036, d25, None),  # 25
        (-1292.6634, 2.8, (1.51633, 64.14)),
        (-25.2528, 0.1, None),
        (41.5849, 4.11, (1.620411, 60.29)),
        (-20.1408, 0.8, (1.84666, 23.78)),
        (-136.7058, 0.1, None),  # 30
        (43.8526, 2.8, (1.712995, 53.87)),
        (-155.6717, d32, None),
        (0.0, 12.8, (1.701546, 41.1)),
        (0.0, 3.55, (1.516798, 64.2)),
        (0.0, 2.21, None),  # 35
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
