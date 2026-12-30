"""Wide-angle lens, 6 elements, 2.018 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.729, 0.1092, -0.04385, 0.01542, -0.003783, 0.0005941, -5.245e-05, 1.934e-06),
    2: (-18.54, 0.1036, 0.008505, -0.07381, 0.0984, -0.0631, 0.02094, -0.002807),
    3: (-0.7543, 0.04812, -0.1193, 0.2153, -0.2508, 0.1673, -0.06072, 0.009454),
    4: (-16.77, 0.01046, -0.05614, 0.1397, -0.2013, 0.1459, -0.04924, 0.006168),
    6: (0.0, 0.05882, -0.103, 0.4386, -1.955, 3.948, -3.575, 0.8594),
    7: (-1.281, -0.09966, 0.1326, -0.3616, 1.089, -2.582, 2.668, -1.03),
    8: (-12.02, -0.2744, 0.07403, 0.2186, -0.7752, 1.442, -1.609, 0.6623),
    9: (-11.56, -0.09221, 0.009499, 0.03385, 0.05094, -0.1398, 0.09124, -0.02026),
    10: (-8.392, 0.08239, -0.2628, 0.6456, -0.8283, 0.6063, -0.2451, 0.04078),
    11: (-2.332, 0.06203, -0.1712, 0.03792, 0.2611, -0.2489, 0.08423, -0.009809),
    12: (-15.45, -0.1195, -0.07327, 0.08995, -0.0335, 0.006082, -0.0005364, 1.753e-05),
    13: (-4.439, -0.1461, 0.07135, -0.02996, 0.009678, -0.002124, 0.0002668, -1.393e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.65117, 0.833, 1.5439),  # 1
    (-3.76272, 0.798, None),
    (-3.97329, 0.375, 1.6713),
    (-3.47482, 0.337, None),
    (0.0, -0.046, None),  # 5
    (3.04673, 0.725, 1.5267),
    (-2.52803, 0.162, None),
    (4.34095, 0.23, 1.6713),
    (2.34646, 0.38, None),
    (-2.75911, 0.71, 1.5439),  # 10
    (-0.77308, 0.05, None),
    (1.21172, 0.3, 1.615),
    (0.57775, 0.346, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.59, None),  # 15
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
