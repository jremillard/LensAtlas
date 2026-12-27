"""US8416505B2/example-7: zoom lens, 11 elements, 4.55 to 140 mm, f/3.03 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d21, d25
    1: (4.55, 3.03, 0.4, 22.29, 4.19, 1.56, 4.07, 0.52),
    2: (23.0, 4.91, 17.68, 7.46, 8.07, 6.99, 2.53, 0.53),
    3: (140.0, 7.0, 32.87, 0.9, 4.72, 19.61, 1.26, 0.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -4.77476e-05, 2.76876e-06, -4.11745e-09),
    9: (0.0, -2.19248e-05, 3.99206e-06, 0.0),
    13: (0.0, -2.02438e-04, 3.20022e-06, 0.0),
    14: (0.0, 4.0147e-04, 3.66199e-06, 0.0),
    21: (0.0, 5.16276e-04, 1.78992e-06, -1.94839e-07),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.17, 1.0, (1.883, 40.76)),  # 1
        (26.183, 4.13, (1.437, 95.1)),
        (-214.568, 0.15, None),
        (24.404, 2.97, (1.497, 81.54)),
        (196.706, d5, None),  # 5
        (250.0, 0.4, (1.883, 40.76)),
        (7.698, 3.53, None),
        (-13.017, 0.45, (1.6779, 54.89)),
        (20.154, 0.25, None),
        (15.549, 1.81, (1.94595, 17.98)),  # 10
        (440.974, d11, None),
        (0.0, 0.3, None),  # 12: stop
        (6.882, 1.92, (1.55332, 71.68)),
        (-37.736, 0.79, None),
        (25.954, 1.62, (1.90366, 31.32)),  # 15
        (5.263, 2.42, (1.51742, 52.43)),
        (-10.993, d17, None),
        (-54.334, 0.4, (1.59201, 67.02)),
        (7.896, d19, None),
        (207.451, 2.27, (1.58913, 61.15)),  # 20
        (-9.652, d21, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d25, None),  # 25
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
