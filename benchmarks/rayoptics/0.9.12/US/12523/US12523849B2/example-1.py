"""Miniature camera lens, 6 elements, 4.32 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    6: (-0.5929, 0.010296, -0.00024203, -0.00014226, -2.8771e-05, -4.204e-06, -7.9621e-07, -1.4047e-07, 1.8692e-07, 4.2623e-08),
    7: (-90.0, -0.0055534, 0.00017644, -0.00076308, 0.00018111, -2.6962e-05, 8.6179e-06, 9.9705e-06, 6.7136e-06, 1.6807e-06),
    8: (90.0, 0.010319, 0.003528, -0.00042814, 0.00024584, -3.3894e-05, -1.1887e-06, 1.6944e-06, 2.3219e-06, 7.6846e-07),
    9: (-36.5869, 0.018089, 0.0022612, 9.2393e-06, 0.00014574, -1.5613e-05, -2.8036e-06, -1.1931e-06, 2.7139e-07, -2.9233e-07),
    10: (70.177, -0.13718, -0.0021811, -0.00040528, 0.00016685, 1.6111e-05, -8.621e-06, -1.1876e-05, -2.5638e-06, -1.473e-06),
    11: (-40.8963, -0.12537, 0.013528, 0.0017672, 0.00067892, 0.00022966, -1.5683e-06, -4.2877e-05, -1.3144e-05, -4.3326e-07),
    12: (-64.1922, -0.078883, 0.014772, -0.0016314, 4.1378e-05, 0.00025336, 7.3899e-05, -3.4555e-05, -1.2093e-05, 6.8585e-07),
    13: (-7.6668, -0.048903, 0.035957, -0.019871, -0.00089538, 0.00085157, -0.00026132, -5.9855e-05, 0.00011045, 5.3485e-05),
    14: (90.0, -0.1392, -0.0092185, 0.0041265, -0.0037932, 0.0019884, -0.00053684, 4.3315e-05, -6.3244e-05, 1.7739e-05),
    15: (19.8743, 0.011645, -0.013014, -0.0034175, -0.0011953, 0.0013716, -0.0014832, 0.0004325, -0.00013907, 8.4365e-05),
    16: (-6.1367, -0.74011, 0.26516, -0.10114, 0.029875, -0.010111, 0.002905, -9.5191e-05, -0.00012255, 0.00012168),
    17: (-5.3965, -0.98969, 0.15224, -0.086318, 0.017272, -0.013166, 0.0044595, -0.00046653, 0.00084923, -0.00014684),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.21, 1.52),  # 1
    (0.0, 0.265, 1.55),
    (0.0, 0.02, 1.53),
    (0.0, 0.5014, None),
    (0.0, -0.2587, None),  # 5
    (1.6201, 0.6894, 1.55),
    (-49.5013, 0.0523, None),
    (-54.1298, 0.2878, 1.67),
    (5.2246, 0.48, None),
    (8.8787, 0.2897, 1.67),  # 10
    (5.5049, 0.1561, None),
    (-4.5183, 0.9823, 1.55),
    (-2.6031, 0.4535, None),
    (-330.6803, 0.5099, 1.55),
    (-13.8248, 0.0351, None),  # 15
    (5.1427, 0.729, 1.54),
    (1.5061, 0.7464, None),  # 17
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
