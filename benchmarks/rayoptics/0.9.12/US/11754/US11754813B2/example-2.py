"""Miniature camera lens, 5 elements, 2.68 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.03166508, 0.06175063, -0.5484121, 1.218451, -1.211958, 0.001501062, 0.0, 0.0, 0.0),
    3: (0.0, -0.1858009, -0.07483854, -0.1927776, -0.1363446, 0.5828685, -0.4717217, 0.0, 0.0, 0.0),
    4: (0.0, -0.3877875, 0.2171191, -1.743992, 2.751087, -1.09987, -0.1661424, 0.0, 0.0, 0.0),
    5: (0.0, -0.2738824, 0.6335431, -1.346926, 1.426215, -0.7857791, 0.1835678, 0.0, 0.0, 0.0),
    6: (0.0, -0.3225875, 1.331739, -1.189293, -0.9369386, 2.794655, -2.247615, 0.6375, 0.0, 0.0),
    7: (-4.039101, -0.6226708, 1.709956, -2.912531, 3.246003, -1.951271, 0.469924, 0.004839694, 0.0, 0.0),
    8: (-1.0, 0.2638937, -0.1228668, -0.5562261, 0.9752468, -0.760877, 0.2893807, -0.04291428, 0.0, 0.0),
    9: (15.47492, 0.3436333, -0.668056, 0.610877, -0.3539887, 0.1222869, -0.02212438, 0.001558688, 0.0, 0.0),
    10: (-9.377219, -0.09400596, -0.2397102, 0.2851345, -0.1383891, 0.03643128, -0.005217288, 0.0003259606, 3.190262e-06, -1.026926e-06),
    11: (-3.95419, -0.1833529, 0.04631007, 0.03555782, -0.05258188, 0.03160545, -0.01041548, 0.001914639, -0.0001822258, 6.906664e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (1.7426, 0.6712, 1.545),
    (35.3824, 0.2466, None),
    (-7.2012, 0.3836, 1.671),
    (-91.2745, 0.1967, None),  # 5
    (-2.4067, 0.5068, 1.545),
    (-0.9065, 0.04, None),
    (-51.3889, 0.3113, 1.671),
    (7.2981, 0.1506, None),
    (1.0273, 0.33, 1.545),  # 10
    (0.6285, 0.4, None),
    (0.0, 0.21, 1.563),
    (0.0, 0.412708, None),  # 13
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
