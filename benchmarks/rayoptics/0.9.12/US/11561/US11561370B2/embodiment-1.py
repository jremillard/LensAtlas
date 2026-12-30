"""Miniature camera lens, 4 elements, 1.87 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.25049, 0.802807, -5.03831, 66.4518, -510.646, 1946.0, -3074.88),
    3: (-70.0785, 0.459343, -9.16699, 80.8623, -563.988, 1850.33, -2493.8),
    4: (24.3843, -1.04588, -2.96786, 29.8288, -548.405, 3105.31, -4974.16),
    5: (79.6255, -0.335511, 1.92769, -29.9257, 90.8357, -13.0703, -17.8777),
    6: (-14.9726, -0.767883, 11.4618, -60.3729, 158.704, -200.99, 93.0516),
    7: (-0.922405, 1.62077, -5.65325, 23.1035, -41.6117, 32.7777, -9.50515),
    8: (-2.15829, -0.902569, 0.920148, -0.375127, 0.0131091, 0.0335168, -0.00677385),
    9: (-5.13648, -0.531484, 0.637673, -0.595682, 0.355957, -0.120424, 0.0174797),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.119302964, None),  # 1
    (0.85691905268, 0.299598334, 1.5445),
    (2.6087552197, 0.216895413, None),
    (-2.64844218448, 0.170620228, 1.6713),
    (-5.19223484586, 0.142551788, None),  # 5
    (-1.04233335616, 0.343394009, 1.5445),
    (-0.489587475158, 0.118626659, None),
    (1.4657445079, 0.246559456, 1.5445),
    (0.53082257153, 0.543724446, None),
    (0.0, 0.145, 1.518),  # 10
    (0.0, 0.211589564, None),  # 11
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
