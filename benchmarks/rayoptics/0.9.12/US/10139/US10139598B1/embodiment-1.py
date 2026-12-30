"""Miniature camera lens, 7 elements, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.33053, -0.0016336, 0.038867, -0.094718, 0.17233, -0.17672, 0.096654, -0.022257),
    2: (12.752, -0.14419, 0.13176, -0.011783, -0.18737, 0.22506, -0.11572, 0.020822),
    3: (13.834, -0.24882, 0.24819, -0.031171, -0.2981, 0.31035, -0.10344, -0.0015138),
    4: (6.8667, -0.16789, 0.14576, -0.032439, -0.054853, -0.35759, 0.64996, -0.32581),
    5: (52.359, -0.064736, -0.03131, 0.30341, -1.3927, 2.5091, -2.2134, 0.77654),
    6: (0.0, -0.021914, -0.026972, -0.0048457, -0.00069702, -0.0032415, 0.0016851, 0.0059607),
    7: (0.0, -0.024017, -0.0010469, 0.0047381, 0.0066446, 0.0014116, -0.00041867, -3.5434e-05),
    8: (87.085, -0.097858, 0.11621, -0.15202, 0.0056626, 0.16525, -0.16007, 0.049962),
    9: (11.129, -0.29879, 0.30915, -0.36815, 0.31647, -0.25725, 0.14643, -0.03943),
    10: (-122.32, -0.24153, 0.020449, 0.20271, -0.33245, 0.26613, -0.1025, 0.015035),
    11: (175.97, -0.011213, -0.11792, 0.13974, -0.12332, 0.06424, -0.017162, 0.0018307),
    12: (-38.628, 0.063024, -0.0055306, -0.047547, 0.029577, -0.008018, 0.0010646, -5.4828e-05),
    13: (2.0163, -0.24109, 0.19573, -0.089282, 0.025467, -0.0043219, 0.00039604, -1.4977e-05),
    14: (-14.154, -0.15048, 0.097936, -0.046095, 0.012947, -0.0021033, 0.000182, -6.4179e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.643, 0.617, 1.5435),  # 1
    (4.427, 0.07, None),
    (4.238, 0.196, 1.6614),
    (2.81, 0.239, None),
    (7.588, 0.296, 1.5435),  # 5
    (-13.437, 0.077, None),
    (-10.783, 0.302, 1.5435),
    (-35.517, 0.281, None),
    (4.476, 0.297, 1.6355),
    (3.89, 0.238, None),  # 10
    (-71.948, 0.17, 1.847),
    (-3.332, 0.628, None),
    (-5.572, 0.247, 1.5348),
    (1.884, 0.3, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.395, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
