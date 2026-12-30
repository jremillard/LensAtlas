"""Miniature camera lens, 5 elements, 3.069 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.17586, -0.031117, 0.89672, -9.6753, 53.995, -175.72, 340.8, -384.36, 227.38, -52.546),
    2: (38.516, -0.17897, 0.79642, -5.1654, 24.786, -81.338, 155.54, -154.16, 57.276, 5.2691),
    3: (93.598, -0.21693, 0.81005, -0.027412, -9.122, 29.518, -49.135, 59.893, -56.334, 27.019),
    4: (11.167, -0.20887, 0.93117, -3.2792, 16.564, -77.916, 224.23, -365.95, 316.21, -111.88),
    5: (-12.762, -0.36379, 1.4111, -12.929, 74.409, -266.65, 594.23, -812.53, 626.32, -205.99),
    6: (-97.648, -0.20504, 0.33605, -3.9348, 19.589, -56.427, 98.802, -105.09, 62.566, -15.824),
    7: (12.447, 0.036615, -0.8331, 3.45, -13.536, 35.039, -54.209, 48.295, -22.735, 4.3608),
    8: (-1.5347, -0.034859, -0.055464, 0.19452, -1.0365, 2.3877, -2.4786, 1.3291, -0.36636, 0.04159),
    9: (-37.613, -0.54775, 0.32667, 0.077335, -0.21367, 0.13343, -0.042995, 0.007608, -0.00067684, 2.1816e-05),
    10: (-4.6127, -0.34555, 0.35519, -0.25945, 0.13424, -0.049058, 0.01231, -0.0020134, 0.00019301, -8.1927e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.368, 0.516, 1.5438),  # 1
    (18.672, 0.066, None),
    (86.37, 0.222, 1.661),
    (3.238, 0.216, None),
    (5.768, 0.433, 1.5438),  # 5
    (8.972, 0.286, None),
    (-4.852, 0.534, 1.5346),
    (-1.161, 0.295, None),
    (1.959, 0.332, 1.5346),
    (0.733, 0.382, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.391, None),  # 12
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
