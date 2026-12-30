"""Wide-angle lens, 5 elements, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.4479, 0.012707, -0.0019511, 0.00022354, -1.6499e-05, 7.5069e-07, -1.9038e-08, 2.0878e-10),
    2: (-13.947, 0.015174, -0.0031832, 0.00053507, -5.9884e-05, 4.1174e-06, -1.5277e-07, 2.3078e-09),
    3: (1.2088, 0.01269, -0.03296, 0.025731, -0.011304, 0.0027434, -0.00035229, 1.7918e-05),
    4: (0.2149, -0.1697, 0.33129, -0.59784, 0.80103, -0.6695, 0.29886, -0.053808),
    5: (8.9909, -0.010676, 0.007667, -0.016177, 0.016991, -0.0085129, 0.0020034, -0.00017996),
    6: (5.1776, -0.088309, 0.037772, -0.01624, -0.00033808, 0.00295, -0.00088405, 7.9929e-05),
    7: (-7.2595, -0.02435, 0.021144, -0.012339, 0.0040102, -0.00072379, 6.7526e-05, -2.5316e-06),
    8: (9.0595, -0.077622, 0.051981, -0.022034, 0.0063112, -0.0010535, 9.1247e-05, -3.1842e-06),
    9: (-0.8742, -0.11137, 0.01714, -0.010223, 0.0064028, -0.0017771, 0.00023058, -1.1685e-05),
    10: (-2.3662, 0.0031667, -0.041313, 0.02193, -0.0064894, 0.0011313, -0.00010496, 3.9159e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.3704, 1.1541, 1.53),  # 1
    (-2.0899, 0.03, None),
    (3.2468, 0.7376, 1.62),
    (1.3327, 1.081, None),
    (7.6889, 1.1034, 1.53),  # 5
    (-5.3517, 0.3021, None),
    (2.5357, 1.027, 1.53),
    (-15.4365, 0.6247, None),
    (1.6267, 1.0031, 1.53),
    (1.6939, 0.8181, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.05, None),  # 12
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
