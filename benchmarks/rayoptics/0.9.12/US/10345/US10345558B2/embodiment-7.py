"""Miniature camera lens, 6 elements, 3.746 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.054349, 0.0093259, 0.021558, -0.040083, -0.0027251, 0.10824, -0.082026, 0.0),
    3: (0.0, -0.028924, 0.14608, -0.16141, 0.027828, 0.085022, -0.057722, 0.0),
    4: (-55.598, -0.066511, 0.07895, 0.043135, -0.17977, 0.070372, 0.027766, 0.0),
    5: (-5.6637, -0.00020194, 0.017938, 0.16512, -0.28668, 0.18241, -0.018931, 0.0),
    6: (0.0, -0.01036, -0.044289, -7.8061e-05, 0.063853, 0.0034075, -0.00065592, 0.0),
    7: (-39.945, -0.045505, -0.074026, 0.018249, 0.0028233, 0.02182, 0.0058173, 0.0),
    8: (0.0, -0.10159, -0.10415, 0.063645, -0.044925, 0.032249, 0.067027, -0.04887),
    9: (12.609, -0.15176, -0.020699, 0.027091, 0.030812, -0.012096, -0.0010896, 0.00071146),
    10: (-12.014, -0.072091, -0.038963, 0.097073, -0.046435, -0.00047437, 0.0041157, -0.0030628),
    11: (-0.36993, 0.069556, -0.050252, 0.027575, 0.009287, -0.0043867, -0.0036441, 0.0012403),
    12: (-4.1762, -0.17384, 0.091151, -0.065923, 0.03852, -0.01222, 0.0019079, -0.00011519),
    13: (-3.7785, -0.088054, 0.029744, -0.01356, 0.0044657, -0.00090854, 0.00010185, -4.6868e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.242, None),  # 1
    (1.675, 0.485, 1.525),
    (-17.683, 0.043, None),
    (3.297, 0.25, 1.582),
    (1.48, 0.345, None),  # 5
    (-9.539, 0.341, 1.525),
    (-4.565, 0.124, None),
    (-6.905, 0.298, 1.525),
    (-6.126, 0.152, None),
    (-1.687, 0.366, 1.582),  # 10
    (-1.737, 0.03, None),
    (2.208, 0.7, 1.525),
    (2.443, 0.293, None),
    (0.0, 0.21, 1.517),
    (0.0, 1.235, None),  # 15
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
