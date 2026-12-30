"""Miniature camera lens, 6 elements, 6.17 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0629, -0.00826, -0.00723, 0.01865, -0.07154, 0.13834, -0.15986, 0.10853, -0.04027, 0.006358),
    2: (-0.9358, 0.038506, -0.01976, 0.04227, -0.10074, 0.15118, -0.14841, 0.098168, -0.03966, 0.00744),
    3: (99.0, 0.038733, 0.024105, -0.01825, 0.046095, -0.18342, 0.31543, -0.2758, 0.12181, -0.02139),
    4: (5.5473, 0.021464, 0.071804, -0.12249, 0.55432, -1.5938, 2.6295, -2.4974, 1.2361, -0.24367),
    5: (-21.7054, 0.070721, 0.041158, 0.50016, -2.515, 7.4701, -13.451, 14.596, -8.7722, 2.2617),
    6: (-10.6681, 0.006305, 0.094084, -0.35465, 1.9084, -6.4284, 13.364, -16.528, 11.211, -3.196),
    7: (81.403, -0.20482, -0.24814, 0.94713, -5.3329, 16.104, -29.998, 33.258, -20.584, 5.5986),
    8: (7.3825, -0.14742, -0.09159, 0.48681, -1.8368, 4.3864, -6.6431, 6.0187, -2.9582, 0.61108),
    9: (3.1288, -0.00763, 0.054016, 0.20964, -0.74217, 1.4996, -2.2486, 2.135, -1.0883, 0.22507),
    10: (99.0, 0.029443, 0.003079, 0.033628, -0.11276, 0.12086, -0.06821, 0.021891, -0.00378, 0.000273),
    11: (-76.6456, -0.04487, 0.016698, -0.00424, 0.001839, -0.00057, 7.36e-05, 1.06e-06, -1.1e-06, 7.17e-08),
    12: (-58.7405, -0.04204, -0.00476, 0.004146, -0.00129, 5.32e-05, 7.91e-05, -2.6e-05, 3.88e-06, -2.2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5847, 0.8908, 1.55),  # 1
    (-8.191, 0.057, None),
    (25.1988, 0.2418, 1.67),
    (3.1558, 0.4564, None),
    (30.6418, 0.24, 1.55),  # 5
    (4.9828, 0.5315, None),
    (-9.237, 0.4105, 1.65),
    (-3.7595, 0.0832, None),
    (-2.3068, 0.2336, 1.55),
    (-43.2184, 0.826, None),  # 10
    (-5.5591, 0.8369, 1.55),
    (-5.7384, 0.2735, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.4165, None),  # 14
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
