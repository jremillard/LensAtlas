"""Miniature camera lens, 6 elements, 1.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.4093, 0.0, -0.63562, 0.0, -0.8351, 0.0, -31.726, 0.0, -657.42, 0.0, -2982.9, 0.0, 129040.0, 0.0, -1137400.0),
    2: (10.0, 0.0, -2.6923, 0.0, 73.21, 0.0, -1130.8, 0.0, 2655.1, 0.0, 47501.0, 0.0, -421910.0, 0.0, 1079800.0),
    3: (10.0, -0.050766, -1.2371, -32.151, 464.52, -2051.3, 4849.0, -9641.2, 12092.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-3.4503, 0.26283, -4.765, 26.103, 13.957, -91.87, -77.447, -1137.8, 4909.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -0.41674, 1.3935, -28.266, 64.828, 17.115, -173.3, -610.65, 1371.7, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-10.485, -0.13257, -4.0047, 12.441, -15.574, -119.61, 176.99, 934.93, -2025.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.38158, -4.163, -11.869, 139.91, 72.511, -2597.6, 7605.5, -7303.3, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, 0.84122, -13.566, 35.144, -22.191, -7.4424, 53.986, -40.183, -50.804, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-10.115, 1.7408, 3.3012, -24.096, 3.881, 130.84, -192.84, -209.71, 83.128, 1368.1, -1349.9, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.20828, 9.8299, -11.472, -33.133, 23.386, 53.03, 37.832, -39.692, -231.37, 195.22, 0.0, 0.0, 0.0, 0.0),
    11: (-12.0, 0.0, -3.6124, 0.0, 11.744, 0.0, -8.5685, 0.0, -11.61, 0.0, 4.2966, 0.0, 11.766, 0.0, 0.0),
    12: (-4.0769, -0.77845, -1.6106, 5.4831, -5.8845, 2.9247, -9.2176, 13.342, 0.42428, -6.7634, 0.91826, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.499, 0.222, 1.535),  # 1
    (33.487, 0.02, None),
    (20.75, 0.079, 1.636),
    (1.039, 0.108, None),
    (1.869, 0.121, 1.535),  # 5
    (5.088, 0.078, None),
    (-1.449, 0.099, 1.636),
    (-1.662, 0.101, None),
    (-25.886, 0.132, 1.535),
    (-1.964, 0.045, None),  # 10
    (0.48, 0.186, 1.535),
    (0.295, 0.136, None),
    (0.0, 0.027, 1.518),
    (0.0, 0.151, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
