"""Miniature camera lens, 6 elements, 3.901 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.1614, -0.13433, 0.064058, -0.071942, 0.0075638, -0.0030656, 0.06329, -0.045443),
    2: (-2.8248, -0.1598, 0.17109, -0.094693, -0.19475, 0.16135, 0.1899, -0.17669),
    3: (0.15105, -0.25304, 0.29118, -0.13303, -0.23293, 0.12045, 0.2733, -0.23485),
    4: (-0.6, -0.15113, 0.24563, -0.16894, -0.022554, 0.053327, -0.02478, -0.0032232),
    5: (-3.6329, -0.19197, 0.043729, 0.014645, -0.011157, -0.13992, -0.072656, 0.22637),
    6: (-3.0323, -0.10909, -0.073498, 0.065503, 0.07691, -0.12357, -0.27444, 0.34539),
    7: (0.0, -0.10968, 0.01062, -0.034272, 0.093124, -0.05465, -0.030712, -0.018722),
    8: (5.6859, -0.094596, 0.033193, 0.024033, -0.0035259, 0.03163, 0.032044, -0.038309),
    9: (-5.5099, -0.13027, -0.03011, -0.046012, -0.0039125, 0.004272, 0.002902, 0.0064919),
    10: (-4.2347, -0.025564, -0.050131, -0.0012635, 0.0019813, 0.001177, 0.00053233, 0.0004006),
    11: (-0.17863, -0.031871, 0.017342, -0.00025723, -0.00014633, -1.2429e-05, -5.9244e-07, 5.5312e-07),
    12: (-6.6314, -0.040322, 0.0086263, -0.0012933, 6.023e-05, 7.4259e-07, 4.7274e-07, -0.0065124),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.634, 0.215, 1.9229),  # 1
    (1.195, 0.035, None),
    (1.262, 0.601, 1.5352),
    (16.87, 0.148, None),
    (1.849, 0.225, 1.6397),  # 5
    (1.962, 0.428, None),
    (-5.05, 0.301, 1.5352),
    (-3.072, 0.44, None),
    (-1.208, 0.282, 1.8929),
    (-1.325, 0.035, None),  # 10
    (2.515, 0.857, 1.5352),
    (1.321, 0.824, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.1, None),  # 14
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
