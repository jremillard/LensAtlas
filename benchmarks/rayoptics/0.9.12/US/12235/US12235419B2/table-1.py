"""Wide-angle lens, 8 elements, 2.21 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    1: (0.0, 0.043893, -0.013809, 0.0030339, -0.00041929, 3.5232e-05, -1.5963e-06, 2.6623e-08, 1.4333e-10, 4.4779e-12, 0.0),
    2: (-1.0, -0.060009, 0.026767, -0.012386, 0.0028224, 0.00026919, -0.00022439, 6.1713e-05, -1.5429e-05, 2.3907e-06, -1.6103e-07),
    3: (0.0, -0.1025, 0.032596, 0.062335, -0.059811, 0.021837, -0.0033184, -1.4311e-05, 6.6623e-05, -1.0306e-05, 9.7923e-07),
    4: (0.0, 0.043497, 0.025202, 0.078071, -0.063743, 0.017687, -0.0037396, 0.0013858, -0.00038733, 6.0832e-05, 0.0),
    5: (0.0, 0.058229, -0.006253, 0.055501, -0.05946, 0.029737, -0.012156, 0.016639, -0.013245, 0.0044924, -0.00080105),
    6: (0.0, 0.090468, -0.047594, 0.47935, -1.0721, 1.4184, -0.74109, 0.0079999, 0.028195, 0.0, 0.0),
    8: (0.0, 0.0161, 0.038029, 0.18976, -1.4556, 4.1241, -5.3081, 2.5599, 0.0, 0.0, 0.0),
    9: (0.0, 0.0092771, -0.083501, 0.30814, -0.69499, 0.90018, -0.60961, 0.15832, 0.0, 0.0, 0.0),
    10: (0.0, 0.036064, -0.022977, 0.0083379, 0.020503, -0.04633, 0.036731, -0.011056, 0.0, 0.0, 0.0),
    11: (0.0, 0.079597, -0.14597, -0.037833, 0.11665, -0.047116, 0.0013337, 0.0032255, -0.0011646, 0.00026455, 0.0),
    12: (0.0, -0.013753, -0.051878, -0.022684, -0.063301, 0.11207, -0.055757, 0.011608, -0.0023275, 0.00060593, 0.0),
    13: (0.0, -0.14539, 0.14709, -0.11073, 0.050968, -0.012735, 0.0015598, -7.0297e-05, 0.0, 0.0, 0.0),
    14: (-1.0, -0.059026, 0.017963, -0.0036479, 0.00045568, -3.6636e-05, 1.7615e-06, -3.3454e-08, -1.2725e-10, -8.9297e-12, 0.0),
    15: (0.0, 0.045112, -0.041153, 0.016129, -0.0030884, 0.00031769, -1.7011e-05, 3.7025e-07, 3.5271e-10, -4.38e-12, 0.0),
    16: (-1.0, -0.10592, -0.015171, 0.01129, -0.0021175, 0.00019662, -9.4121e-06, 1.8607e-07, 1.3467e-10, -1.559e-12, -3.7193e-13),
    17: (-1.0, -0.17393, 0.042327, -0.0073182, 0.00084574, -5.9967e-05, 2.3205e-06, -3.7267e-08, -2.3638e-12, 8.604e-15, 7.8461e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.9311, 0.3, 1.55),  # 1
    (1.4015, 0.3294, None),
    (2.3823, 0.4019, 1.57),
    (6.1915, 0.2067, None),
    (2.405, 0.644, 1.65),  # 5
    (3.3352, 0.3508, None),
    (0.0, -0.0233, None),
    (7.0586, 0.4078, 1.55),
    (-8.3731, 0.1153, None),
    (11.2154, 0.9305, 1.55),  # 10
    (-1.873, 0.0544, None),
    (-3.9685, 0.5, 1.67),
    (7.2239, 0.3642, None),
    (2.5466, 1.2355, 1.55),
    (-5.6444, 0.1769, None),  # 15
    (1.6063, 0.5, 1.65),
    (1.1508, 0.663, None),
    (0.0, 0.231, 1.52),
    (0.0, 0.3618, None),  # 19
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
