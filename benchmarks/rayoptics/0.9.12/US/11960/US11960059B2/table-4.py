"""Miniature camera lens, 6 elements, 2.22 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    1: (50.0, 0.040985, -0.08505, 0.063686, -0.027834, 0.0076291, -0.0012799, 0.00011798, -4.5047e-06, 0.0, 0.0),
    2: (-8.4494, 0.13791, -0.28143, 0.17192, 0.06238, -0.1348, 0.069921, -0.015968, 0.0013902, 0.0, 0.0),
    3: (0.2801, -0.072862, 0.21828, -1.8761, 7.9153, -18.042, 24.086, -15.92, 0.0, 0.0, 0.0),
    4: (1.3439, 0.10785, -0.83729, 8.9297, -55.639, 212.03, -469.01, 429.47, 0.0, 0.0, 0.0),
    6: (-1.1636, -0.14586, -0.10708, 0.24929, -17.71, 104.38, -267.75, 151.81, 0.0, 0.0, 0.0),
    7: (-1.9642, -0.25366, 0.68935, -6.9504, 32.1, -89.02, 130.34, -82.837, 0.0, 0.0, 0.0),
    8: (42.8873, -0.47971, 1.734, -9.7005, 33.405, -68.727, 76.28, -35.41, 0.0, 0.0, 0.0),
    9: (-0.1225, -0.35939, 0.77764, -2.0651, 3.8785, -4.6805, 3.1587, -0.86644, 0.0, 0.0, 0.0),
    10: (-4.6295, 0.094431, -0.65698, 2.1304, -3.2431, 2.649, -1.1823, 0.26966, -0.024332, 0.0, 0.0),
    11: (-1.8709, 0.025534, -0.48264, 1.1129, -1.5567, 1.449, -0.7874, 0.2205, -0.024511, 0.0, 0.0),
    12: (-2.2269, -0.21257, 0.095714, -0.026657, -0.0011196, 0.0034205, -0.00099081, 0.00012006, -5.4698e-06, 0.0, 0.0),
    13: (-3.3375, -0.059761, -0.01378, 0.032785, -0.021475, 0.0077683, -0.0016968, 0.00022069, -1.5632e-05, 0.0, 4.6199e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.9953, 0.24, 1.53),  # 1
    (1.9263, 0.2813, None),
    (1.2785, 0.3451, 1.56),
    (4.2824, 0.0907, None),
    (0.0, 0.0588, None),  # 5
    (-7.46, 0.5912, 1.55),
    (-1.0589, 0.03, None),
    (-6.0777, 0.221, 1.67),
    (4.2464, 0.3447, None),
    (-1.1996, 0.7694, 1.55),  # 10
    (-0.8082, 0.03, None),
    (1.0882, 0.4547, 1.55),
    (0.6749, 0.6661, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4816, None),  # 15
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
