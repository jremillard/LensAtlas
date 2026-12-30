"""Miniature camera lens, 6 elements, 4.2 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.008250831, 0.03412558, -0.07928455, 0.1205479, -0.1133149, 0.05931944, -0.01358122),
    3: (6.0, -0.04756115, -0.02869608, 0.179571, -0.3343517, 0.3138071, -0.1512313, 0.02846696),
    4: (-5.7, -0.1939115, 0.1135272, -0.01939973, -0.05069967, 0.07392736, -0.04971009, 0.01240675),
    5: (-2.666846, -0.1631997, 0.08228227, 0.06596435, -0.1703406, 0.1648079, -0.08223562, 0.0165131),
    6: (-2.334299, -0.03200503, -0.002029252, 0.015581, -0.07997239, 0.1062212, -0.0694683, 0.01708493),
    7: (6.408878, -0.09753019, 0.1918047, -0.2341745, 0.1646761, -0.06385484, 0.008268844, 0.001076993),
    8: (-0.9480977, -0.1096522, 0.3753654, -0.4673874, 0.3693427, -0.1772271, 0.04776811, -0.005593317),
    9: (0.01579354, -0.1491043, 0.2916976, -0.2788941, 0.1719661, -0.06247923, 0.01249695, -0.001076565),
    10: (-3.167669, -0.07887234, 0.04804909, -0.04227938, 0.01451086, -0.0009948002, -0.0006283015, 0.000112088),
    11: (-0.2864773, -0.09498601, 0.04868364, -0.0406578, 0.01813905, -0.004690709, 0.0006471487, -3.656809e-05),
    12: (-2.716815, -0.2942936, 0.1912159, -0.08617938, 0.02315612, -0.003488931, 0.0002743643, -8.80347e-06),
    13: (-3.744569, -0.1644407, 0.09461216, -0.03975326, 0.01011753, -0.001459027, 0.0001096101, -3.326714e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.348485, None),  # 1
    (2.0094740359, 0.581756, 1.544503),
    (5.8725697594, 0.267292, None),
    (3.2896675514, 0.248649, 1.661172),
    (2.2329735534, 0.299627, None),  # 5
    (6.311257094, 0.65093, 1.544503),
    (-4.5672785225, 0.236208, None),
    (-1.4676797926, 0.47266, 1.61422),
    (-2.2065584324, 0.105027, None),
    (2.0991562331, 0.528446, 1.544503),  # 10
    (2.0384048951, 0.312116, None),
    (1.365190376, 0.496598, 1.534809),
    (1.1921494944, 0.3, None),
    (0.0, 0.15, 1.563),
    (0.0, 0.852573, None),  # 15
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
