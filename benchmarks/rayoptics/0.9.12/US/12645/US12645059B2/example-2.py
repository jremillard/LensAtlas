"""US12645059B2/example-2: zoom lens, 12 elements, 16.48 to 34.36 mm, f/4.11 to 4.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d14, d18, d23
    1: (16.48, 4.11, 18.66, 9.75, 1.97, 16.92),
    2: (24.34, 4.11, 7.05, 8.05, 3.3, 24.25),
    3: (34.36, 4.1, 0.1, 6.19, 4.91, 32.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.03908568, 8.8551726e-06, -4.0532208e-08, 1.3746027e-10, -5.3929845e-13, 5.7314038e-16),
    4: (-1.77920273, 8.8118018e-05, -7.2398157e-08, 5.6229935e-10, -1.9491933e-12, -1.6758157e-15),
    15: (0.0, -2.1597318e-05, -8.6133358e-08, 1.3655419e-09, -2.6126294e-11, 1.6113117e-13),
    16: (0.0, -7.5771434e-06, -1.4153489e-07, 3.1031103e-09, -4.2922173e-11, 2.3260708e-13),
    22: (1.6234001, -3.1627312e-05, 4.3166744e-07, -8.454144e-09, 8.0208311e-11, -3.9191588e-13),
    23: (-7.1317456, -6.5462222e-05, 1.8282822e-07, -3.4666022e-09, 1.9771862e-11, -7.9951929e-14),
}  # fmt: skip


def rows(d8, d14, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.7337, 1.0624, (1.83971, 45)),  # 1
        (18.4957, 3.8661, None),
        (27.7795, 1.7498, (1.80625, 40.91)),
        (13.0989, 11.1582, None),
        (-36.1401, 0.6998, (1.4586, 90.19)),  # 5
        (41.1735, 0.044, None),
        (32.1481, 4.411, (1.71736, 29.52)),
        (-136.7313, d8, None),
        (27.8906, 2.2498, (1.89795, 20.21)),
        (102.2212, 2.473, None),  # 10
        (28.648, 0.8001, (1.99755, 22.73)),
        (12.0883, 4.5098, (1.52048, 76)),
        (-357.2532, 0.9999, None),
        (0.0, d14, None),  # 14: stop
        (18.4859, 5.4999, (1.43875, 94.66)),  # 15
        (-28.4815, 0.1, None),
        (22.1654, 1.0799, (1.48749, 70.24)),
        (15.5775, d18, None),
        (70.0908, 0.9, (1.80682, 48.36)),
        (12.1336, 5.9324, (1.51742, 52.43)),  # 20
        (-47.5221, 6.8559, None),
        (-18.6937, 0.9998, (1.7645, 49.1)),
        (-34.8873, d23, None),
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
