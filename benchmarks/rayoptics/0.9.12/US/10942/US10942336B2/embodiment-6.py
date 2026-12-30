"""Miniature camera lens, 7 elements, 4.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-12.3728, 0.22378, -0.32805, 0.39242, -0.33198, 0.062972, 0.18434, -0.21725, 0.10501, -0.019457),
    3: (-21.3694, -0.004833, -0.092887, 0.13267, -0.25442, 0.38644, -0.35687, 0.19302, -0.05436, 0.0059799),
    4: (-19.2486, -0.039768, -0.024737, -0.035924, 0.13163, -0.040276, -0.094433, 0.10938, -0.049493, 0.0092406),
    5: (-19.1453, -0.049095, 0.090365, -0.31474, 0.50686, -0.27501, -0.27459, 0.50122, -0.28197, 0.057591),
    6: (70.1801, -0.079525, 0.21949, -0.7153, 1.5039, -2.0829, 1.8031, -0.90727, 0.24076, -0.026241),
    7: (-25.1283, 0.08118, -0.095046, 0.0962, 0.049803, -0.52282, 1.0996, -1.1481, 0.62469, -0.13931),
    8: (-77.5697, -0.060061, 0.065821, -0.3561, 1.2419, -2.6644, 3.4934, -2.7605, 1.2097, -0.2246),
    9: (-99.0, -0.083799, -0.0045087, -0.0024146, 0.23349, -0.64324, 0.81359, -0.55072, 0.19603, -0.02983),
    10: (-99.0, -0.085907, 0.0028808, 0.0013921, 0.23419, -0.64371, 0.8136, -0.55072, 0.19603, -0.02983),
    11: (-415.6024, -0.054363, -0.058127, 0.041667, 0.077077, -0.14811, 0.10662, -0.034444, 0.0035919, 0.00019656),
    12: (-179.3103, 0.18572, -0.4653, 0.64862, -0.73107, 0.59192, -0.32167, 0.10927, -0.020658, 0.0016459),
    13: (-25.7098, 0.042958, -0.038144, -0.017949, 0.030445, -0.017047, 0.0052659, -0.00093826, 9.0005e-05, -3.6028e-06),
    14: (-2.474, -0.27483, 0.17042, -0.087469, 0.034597, -0.0092922, 0.0016177, -0.00017594, 1.0969e-05, -3.0262e-07),
    15: (-4.2473, -0.13672, 0.076015, -0.035259, 0.011645, -0.0026583, 0.00041965, -4.4282e-05, 2.7964e-06, -7.8798e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2938, None),  # 1
    (1.8301, 0.4379, 1.54),
    (3.6626, 0.1805, None),
    (4.4099, 0.427, 1.54),
    (-7.0297, 0.03, None),  # 5
    (10.7761, 0.258, 1.66),
    (2.784, 0.3501, None),
    (-35.5522, 0.25, 1.64),
    (-5.6734, 0.1027, None),
    (-4.3016, 0.3753, 1.64),  # 10
    (-6.9152, 0.2811, None),
    (6.8, 0.596, 1.64),
    (6.0503, 0.2173, None),
    (1.9536, 0.5744, 1.54),
    (1.3403, 0.2707, None),  # 15
    (0.0, 0.3, 1.52),
    (0.0, 0.5491, None),
    (0.0, 0.004522, None),  # 18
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
