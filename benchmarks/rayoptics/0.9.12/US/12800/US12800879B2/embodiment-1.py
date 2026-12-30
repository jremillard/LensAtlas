"""Wide-angle lens, 8 elements, 2.749 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-3.0952, 0.00092876, -0.00016543, 2.1504e-05, -4.9095e-06, 6.5918e-07, -4.9372e-08, 1.578e-09),
    4: (-0.32536, 0.007187, -0.0016268, 0.00025824, -2.1183e-05, 3.1668e-07, 8.3961e-08, -4.6585e-09),
    5: (-2.3462, 0.0099827, -0.0057279, 0.0018625, -0.00036627, 4.3925e-05, -2.9448e-06, 8.4213e-08),
    6: (-6.5124, 0.002929, -0.0016953, 0.00096389, -0.00023428, 3.2577e-05, -2.4368e-06, 7.4744e-08),
    9: (0.32549, -0.0055661, 0.00065346, -0.00019589, 5.499e-05, -9.961e-06, 9.693e-07, -3.8653e-08),
    10: (-1.1348, 0.00036127, -0.00011343, 5.8739e-05, -1.8762e-05, 3.4987e-06, -3.3425e-07, 1.3007e-08),
    15: (-0.48735, 0.0016486, 0.00015025, -4.4037e-05, 8.9871e-06, -1.034e-06, 6.2087e-08, -1.5113e-09),
    16: (-30.807, -0.0078264, 0.0022895, -0.00042858, 5.8303e-05, -4.9779e-06, 2.3764e-07, -4.8267e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.164, 0.7, 2.0033),  # 1
    (3.291, 2.542, None),
    (-10.875, 3.605, 1.8514),
    (-4.47, 0.298, None),
    (-2.906, 0.6, 1.4959),  # 5
    (15.972, 0.108, None),
    (11.392, 3.547, 2.0007),
    (48.112, 0.12, None),
    (4.574, 2.498, 1.4959),
    (-4.213, 0.115, None),  # 10
    (7.002, 2.277, 1.497),
    (-3.724, 0.0, None),
    (-3.724, 0.519, 1.8052),
    (6.262, 1.468, None),
    (25.02, 1.603, 1.7738),  # 15
    (-7.036, 0.5, None),
    (0.0, 0.5, 1.5233),
    (0.0, 2.0, None),  # 18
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
