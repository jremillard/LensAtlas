"""Miniature camera lens, 6 elements, 4.044 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.49814, -0.012852874, 0.004389838, -0.011542203, 0.013514088, -0.009959047, 0.002844214, -0.000775453),
    2: (-0.075812, -0.042445913, 7.09603e-05, 0.008359929, -0.003608666, -0.01496663, 0.007404718, -0.001553431),
    3: (-4.6171, 0.017288938, -0.036825854, 0.00263155, 0.03573633, -0.073100279, 0.032465233, -0.003363883),
    4: (14.174, -0.035738655, -0.036331671, -0.041145417, 0.059556087, -0.066338017, 0.028279306, -0.001235391),
    5: (-2441000.0, -0.072583706, -0.027341837, -0.05837098, -0.00808837, 0.027557339, 0.003758393, -0.001961905),
    6: (13836.0, -0.054714326, 0.035597408, -0.14079772, 0.15375915, -0.086579874, 0.021078863, -0.000192599),
    7: (3.0803, -0.034372643, 0.059141411, 0.077997664, -0.056807699, -0.012493167, 0.020306076, -0.004436774),
    8: (-0.33582, 0.007729826, -0.033705372, 0.06276003, -0.036303177, 0.018230264, -0.002842199, 1.36228e-07),
    9: (-12.075, 0.021611728, -0.20175167, 0.36136588, -0.43063312, 0.3018307, -0.11166349, 0.016778878),
    10: (-0.17805, -0.16440848, 0.23678271, -0.2574559, 0.17148081, -0.063698791, 0.0124, -0.00099),
    11: (-9.8903, -0.16440848, 0.031076595, -0.002277118, -0.000272477, 1.44e-05, 7.67e-06, -7.13e-07),
    12: (-3.4608, -0.10692622, 0.016569487, -0.002982453, 0.000316586, -1.77e-05, 4.2e-07, -2.89e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.924, 0.256, 1.6828),  # 1
    (2.014, 0.084, None),
    (2.0, 0.465, 1.514),
    (5.435, 0.344, None),
    (166.979, 0.206, 2.0959),  # 5
    (166.872, 0.294, None),
    (-2.856, 0.581, 1.53),
    (-1.464, 0.048, None),
    (-1.77, 0.271, 1.614),
    (-8.674, 0.164, None),  # 10
    (1.46, 1.178, 1.537),
    (1.715539, 0.677, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.656, None),  # 14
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
