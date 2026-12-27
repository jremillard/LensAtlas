"""US8031256B2/embodiment-1: zoom lens, 8 elements, 10.66 to 30.7 mm, f/2.87 to 5.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d13, d15, d17
    1: (10.66, 2.87, 19.6, 8.216, 4.611, 1.845018),
    2: (17.73, 3.85, 9.457, 17.057, 3.458, 1.805575),
    3: (30.7, 5.6, 2.6, 30.49, 1.941, 1.815287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -4.36401e-05, -3.25193e-08, -1.24322e-09, -1.28479e-11),
    8: (0.0, -5.83542e-05, -9.72397e-07, -9.85293e-09, -3.82243e-11),
    13: (0.0, 3.98093e-04, 1.10969e-06, 2.44889e-07, -1.48418e-08),
    14: (0.0, 8.38274e-05, -1.06067e-06, 8.5596e-09, -2.8655e-11),
    15: (0.0, 1.87976e-04, -2.66297e-06, 2.04079e-08, -7.03426e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.741, 1.0, (1.883, 40.8)),  # 1
        (11.287, 4.0, None),
        (53.365, 0.997, (1.618, 63.9)),
        (25.235, 0.9, None),
        (19.4, 1.75, (1.923, 20.9)),  # 5
        (39.412, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (10.366, 3.504, (1.851, 40.1)),
        (-11.916, 0.5, (1.6727, 32.2)),
        (9.372, 0.373, None),  # 10
        (7.878, 1.485, (2.00069, 25.5)),
        (4.931, 2.74, (1.694, 53.2)),
        (9.684, d13, None),
        (26.993, 3.3, (1.694, 53.2)),
        (-50.286, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
