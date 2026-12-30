"""Wide-angle lens, 6 elements, 2.677 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (2.043, 0.215, -0.174, 0.152, -0.113, 0.062, -0.024, 0.006, -0.001, 0.0),
    2: (11.76, 0.191, 1.144, -7.589, 27.924, -63.726, 92.239, -82.149, 40.989, -8.804),
    3: (-3.104, -0.127, 2.187, -19.857, 112.497, -414.0, 982.9, -1451.0, 1209.3, -434.4),
    4: (-1.784, -0.13, 1.088, -5.678, 17.437, -35.316, 46.95, -39.413, 18.937, -3.976),
    5: (-3.664, -0.349, 1.336, -4.511, 10.579, -17.293, 19.155, -13.702, 5.702, -1.046),
    6: (-1.634, -0.335, 0.73, -1.408, 1.988, -2.016, 1.444, -0.709, 0.219, -0.032),
    7: (70.689, 0.001, 0.083, -0.299, 0.584, -0.733, 0.584, -0.283, 0.076, -0.009),
    8: (-0.586, 0.119, -0.376, 0.75, -0.96, 0.78, -0.402, 0.126, -0.022, 0.002),
    9: (-74.916, 0.128, -0.451, 0.704, -0.748, 0.53, -0.246, 0.07, -0.011, 0.001),
    10: (12.571, 0.081, -0.237, 0.227, -0.125, 0.043, -0.01, 0.001, 0.0, 0.0),
    11: (-27.074, -0.141, -0.062, 0.093, -0.04, 0.009, -0.001, 0.0, 0.0, 0.0),
    12: (-0.821, -0.296, 0.139, -0.051, 0.014, -0.003, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.8875, 0.4058, 1.5459),  # 1
    (3.6126, 0.6457, None),
    (3.7477, 1.0307, 1.5459),
    (-1.5308, 0.03, None),
    (3.0558, 0.23, 1.6795),  # 5
    (1.768, 0.4652, None),
    (-11.5612, 0.9728, 1.5459),
    (-1.6555, 0.03, None),
    (9.6839, 0.39, 1.6461),
    (9.3906, 0.5173, None),  # 10
    (4.6765, 0.46, 1.6461),
    (1.3598, 0.2275, None),
    (0.0, 0.11, 1.5183),
    (0.0, 0.626, None),  # 14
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
