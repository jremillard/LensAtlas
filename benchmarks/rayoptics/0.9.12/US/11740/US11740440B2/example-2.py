"""Miniature camera lens, 7 elements, 4.78 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.81403, 0.018458, -0.01587, 0.040524, -0.05141, 0.039216, -0.01782, 0.004452, -0.0005, 0.0),
    3: (-28.9884, -0.02351, -0.02064, 0.124027, -0.20592, 0.182963, -0.09391, 0.026117, -0.00306, 0.0),
    4: (1.796376, -0.07504, 0.01795, 0.161118, -0.31503, 0.303122, -0.16438, 0.048212, -0.00592, 0.0),
    5: (-1.46222, -0.04309, -0.00873, 0.218095, -0.4317, 0.454673, -0.27134, 0.086303, -0.0109, 0.0),
    6: (0.0, -0.052, 0.06265, -0.19937, 0.355711, -0.40542, 0.2758, -0.10205, 0.01585, 0.0),
    7: (0.0, -0.08525, 0.064392, -0.08459, 0.044685, 0.006742, -0.02712, 0.015498, -0.00299, 0.0),
    8: (-7.50001, -0.16399, 0.084469, -0.08276, 0.015417, 0.061135, -0.07142, 0.032225, -0.00529, 0.0),
    9: (-43.3425, -0.1266, 0.069772, -0.07553, 0.051084, -0.01523, -0.00117, 0.001736, -0.00026, 0.0),
    10: (-35.8472, -0.06738, 0.092799, -0.10368, 0.066192, -0.02429, 0.004609, -0.00033, -2.2e-06, 0.0),
    11: (-1.46337, 0.028986, -0.03645, 0.033498, -0.01976, 0.00718, -0.00146, 0.000152, -6.2e-06, 0.0),
    12: (7.571482, 0.093447, -0.13638, 0.088737, -0.03529, 0.008254, -0.00109, 7.54e-05, -2.1e-06, 0.0),
    13: (7.072576, 0.109022, -0.13757, 0.074103, -0.02415, 0.004937, -0.00061, 4.13e-05, -1.2e-06, 0.0),
    14: (-2.95923, -0.02983, -0.04958, 0.034186, -0.00928, 0.001372, -0.00012, 5.42e-06, -1.1e-07, 0.0),
    15: (-1.24296, -0.11909, 0.039373, -0.00957, 0.001829, -0.00027, 2.93e-05, -2e-06, 8.13e-08, -1.4e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (2.0038, 0.8292, 1.545),
    (10.6672, 0.1115, None),
    (6.8828, 0.22, 1.678),
    (3.5437, 0.3914, None),  # 5
    (17.2405, 0.4683, 1.545),
    (29.6974, 0.2088, None),
    (9.6988, 0.295, 1.667),
    (9.4856, 0.3915, None),
    (-6.824, 0.613, 1.545),  # 10
    (-1.8681, 0.03, None),
    (-50.4276, 0.5112, 1.545),
    (-12.6314, 0.4309, None),
    (-4.9035, 0.43, 1.545),
    (2.4672, 0.1292, None),  # 15
    (0.0, 0.11, 1.519),
    (0.0, 0.72, None),  # 17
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
