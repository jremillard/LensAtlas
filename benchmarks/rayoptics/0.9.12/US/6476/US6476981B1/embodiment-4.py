"""Projection television lens with plastic aspheres, 11.81 mm F/3, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (61.47392, 3.488096e-05, -8.556207e-08, 1.233159e-10, -6.151001e-14, -1.239872e-17, 2.221955e-20),
    2: (-2.371598, 3.8106e-05, -1.308669e-07, 2.38922e-10, -1.636992e-13, -1.300786e-18, 3.143226e-20),
    17: (-86.91896, 4.192842e-06, -1.59226e-07, -2.239349e-10, 2.687869e-12, -9.251255e-15, 1.213119e-17),
    18: (-6.846372, 5.081868e-06, -6.216346e-08, -5.053071e-10, 3.187124e-12, -8.53166e-15, 8.608394e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-857.1902, 4.0, 1.491),  # 1
    (839.5905, 0.3465107, None),
    (39.5185, 2.1, 1.804),
    (21.66613, 10.11072, None),
    (519.9764, 4.308265, 1.712995),  # 5
    (31.62875, 13.59448, None),
    (226.9871, 16.99916, 1.816),
    (657.5562, 15.64538, None),
    (35.46391, 3.0, 1.80518),
    (428.4993, 8.782068, None),  # 10
    (0.0, 14.91222, None),
    (-22.46445, 1.499389, 1.846658),
    (22.46445, 6.6, 1.804),
    (-57.64896, 2.022524, None),
    (41.30102, 8.0, 1.8042),  # 15
    (-45.14387, 0.3159966, None),
    (79.84504, 2.7, 1.491),
    (-159.4793, 5.05, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.558623, None),  # 22
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
