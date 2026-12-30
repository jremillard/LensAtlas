"""Miniature camera lens, 9 elements, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.18537, 0.0072264, -0.0062721, 0.0024836, -0.00045125, 3.4202e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-2.2156, 0.029106, -0.016447, -0.0034735, 0.0050378, -0.0016634, 0.000236, -1.1641e-05, 0.0, 0.0),
    3: (-5.2245, 0.018497, 0.0051515, -0.011712, 0.0044718, -0.00076302, 5.6981e-05, 0.0, 0.0, 0.0),
    4: (-10.0, -0.24127, 0.3025, -0.1741, 0.05012, -0.0062339, 1.6973e-05, 4.415e-05, 0.0, 0.0),
    5: (-5.3979, -0.27602, 0.32442, -0.191, 0.061297, -0.010107, 0.00066904, 0.0, 0.0, 0.0),
    6: (1.0952, -0.099029, 0.09575, -0.055462, 0.018265, -0.0031095, 0.00021115, 0.0, 0.0, 0.0),
    7: (-3.1671, -0.018039, 0.0021415, 0.0037016, -0.0039116, 0.0015053, -0.00026639, 1.8427e-05, 0.0, 0.0),
    8: (6.1767, -0.015365, -0.0054713, 0.0076114, -0.004676, 0.0014319, -0.00022893, 1.4855e-05, 0.0, 0.0),
    9: (-3.4129, 0.0095633, -0.041504, 0.040958, -0.0254, 0.0098486, -0.0023358, 0.00030345, -1.6229e-05, 0.0),
    10: (-9.9491, 0.041986, -0.08256, 0.059324, -0.025509, 0.0067701, -0.0011062, 0.000104, -4.3078e-06, 0.0),
    11: (2.016, 0.035363, -0.071241, 0.048645, -0.014582, 0.0005669, 0.00089886, -0.0002627, 3.0705e-05, -1.3528e-06),
    12: (-9.7464, -0.0034615, -0.017949, 0.011537, -0.0026649, -7.3661e-05, 0.00017173, -3.7104e-05, 3.4385e-06, -1.2165e-07),
    13: (-10.0, 0.039226, -0.014375, -0.0024682, 0.0033718, -0.0012375, 0.00024477, -2.7896e-05, 1.7287e-06, -4.5256e-08),
    14: (9.9802, 0.0010227, -0.0016541, -0.001161, 0.00074047, -0.00018976, 2.5168e-05, -1.6461e-06, 4.0936e-08, 6.1346e-11),
    15: (-0.85429, -0.024355, -0.0024763, 0.0014224, -0.00033887, 5.7394e-05, -7.6877e-06, 6.8169e-07, -3.2518e-08, 6.212e-10),
    16: (-6.8444, 0.032675, -0.01858, 0.005095, -0.00086058, 9.234e-05, -6.2848e-06, 2.6212e-07, -6.0975e-09, 6.0477e-11),
    17: (-9.7823, -0.028394, 0.0060661, -0.0014135, 0.00027842, -3.2806e-05, 2.2468e-06, -8.8837e-08, 1.8887e-09, -1.6753e-11),
    18: (-0.33855, -0.024589, 0.0050083, -0.00089536, 0.00011316, -9.4426e-06, 4.9641e-07, -1.5647e-08, 2.6882e-10, -1.9287e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.178, 0.555, 1.5444),  # 1
    (3.698, 0.05, None),
    (3.358, 0.422, 1.5444),
    (2.53, 0.05, None),
    (2.405, 0.3, 1.68),  # 5
    (3.407, 0.487, None),
    (6.439, 0.586, 1.5444),
    (8.959, 0.354, None),
    (24.257, 0.531, 1.551),
    (-8.34, 0.176, None),  # 10
    (-5.432, 0.38, 1.661),
    (-16.65, 0.435, None),
    (-12.006, 0.46, 1.5661),
    (-14.589, 0.053, None),
    (2.395, 0.569, 1.5444),  # 15
    (4.665, 1.803, None),
    (-5.396, 0.513, 1.5444),
    (7.117, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.166, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
