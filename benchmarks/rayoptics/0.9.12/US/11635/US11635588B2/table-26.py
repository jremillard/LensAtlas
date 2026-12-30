"""Miniature camera lens, 6 elements, 4.9 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0187, 0.0022748, -0.017378, 0.075126, -0.19107, 0.30098, -0.29438, 0.17222, -0.054929, 0.0071684),
    3: (0.0, -0.032845, 0.013802, -0.094375, 0.28391, -0.52545, 0.6052, -0.42217, 0.16279, -0.026593),
    4: (-72.8314, -0.054105, 0.047681, -0.072269, 0.31815, -0.7712, 1.0839, -0.88517, 0.39171, -0.072351),
    5: (-2.1326, -0.023937, 0.085681, -0.10079, 0.16999, 0.096151, -0.81711, 1.3434, -0.98929, 0.29465),
    6: (5.4689, -0.049375, -0.0082225, 0.027759, -0.30181, 1.0177, -1.9694, 2.2459, -1.4134, 0.38201),
    7: (-3.9904, -0.034744, -0.081843, 0.39403, -1.3324, 2.6817, -3.408, 2.6646, -1.1752, 0.22515),
    8: (-99.0, -0.023015, -0.57182, 1.968, -4.4389, 6.5405, -6.2333, 3.7074, -1.2536, 0.18334),
    9: (99.0, 0.00070218, -0.38887, 0.84163, -1.1448, 1.0033, -0.54036, 0.17158, -0.029383, 0.0020789),
    10: (-98.9996, 0.13615, -0.28454, 0.32571, -0.28242, 0.16274, -0.058427, 0.012492, -0.0014513, 7.0363e-05),
    11: (99.0, 0.060902, -0.095616, 0.08199, -0.059242, 0.02829, -0.0082537, 0.0014272, -0.00013527, 5.4422e-06),
    12: (-0.9822, -0.26895, 0.14718, -0.071647, 0.025933, -0.0060115, 0.00086407, -7.4951e-05, 3.6157e-06, -7.4998e-08),
    13: (-1.0, -0.26931, 0.16946, -0.089013, 0.031964, -0.0074146, 0.0010856, -9.6525e-05, 4.7503e-06, -9.9168e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6153, None),  # 1
    (1.5947, 0.8499, 1.55),
    (4.9253, 0.1328, None),
    (15.5668, 0.25, 1.67),
    (4.7611, 0.1956, None),  # 5
    (5.7276, 0.316, 1.55),
    (9.9446, 0.3364, None),
    (-285.0071, 0.2729, 1.65),
    (500.0, 0.4948, None),
    (-873.6169, 0.5744, 1.67),  # 10
    (-1652.9011, 0.1695, None),
    (2.8422, 0.6774, 1.64),
    (1.6045, 0.429, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4237, None),  # 15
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
