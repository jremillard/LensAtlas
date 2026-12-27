"""US8804249B2/example-10: zoom lens, 11 elements, 4.7 to 22.46 mm, f/1.95 to 2.89. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19
    1: (4.7, 1.95, 0.3, 18.43, 5.38, 3.45),
    2: (10.29, 2.32, 5.6, 6.66, 6.75, 6.22),
    3: (22.46, 2.89, 12.94, 1.8, 12.25, 6.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.41465e-05, -7.15645e-06, 1.70017e-07, -3.54562e-09),
    7: (0.0, -3.13273e-05, -5.80335e-06, 9.38249e-08, -1.34702e-09),
    11: (0.0, -5.32267e-05, 1.38711e-06, -1.22321e-07, -8.75101e-10),
    12: (0.0, 2.51071e-04, -3.49406e-08, -1.79863e-07, 0.0),
    17: (0.0, 4.13729e-05, 4.26591e-06, 9.35627e-07, 0.0),
    18: (0.0, -7.25152e-05, -1.54743e-06, 1.31128e-07, -1.9431e-09),
    20: (0.0, -1.04341e-03, 6.83789e-05, -2.33834e-06, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.312, 0.6, (1.94595, 17.98)),  # 1
        (19.0, 2.87, (1.804, 46.57)),
        (170.948, d3, None),
        (60.0, 0.4, (1.91082, 35.25)),
        (6.5, 3.85, None),  # 5
        (-17.476, 0.4, (1.8061, 40.92)),
        (35.984, 0.3, None),
        (23.144, 1.8, (1.94595, 17.98)),
        (-47.0, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (8.395, 2.0, (1.7432, 49.34)),
        (-104.289, 1.28, None),
        (12.96, 1.3, (1.7432, 49.34)),
        (-185.847, 0.4, (1.8081, 22.76)),
        (6.953, 1.0, None),  # 15
        (155.749, 1.01, (1.497, 81.54)),
        (-16.453, d17, None),
        (9.203, 1.25, (1.52542, 55.78)),
        (30.0, d19, None),
        (-29.0, 0.5, (1.52542, 55.78)),  # 20
        (-63.709, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
