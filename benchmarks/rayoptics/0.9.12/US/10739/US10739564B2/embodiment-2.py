"""Miniature camera lens, 5 elements, 3.367 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.020982, -0.014909, 0.11384, -0.442, 1.0208, -1.4791, 1.2359, -0.50338),
    2: (-56.157, 0.0074683, -0.33913, 1.4921, -3.9811, 6.2929, -5.3645, 1.83),
    3: (107.66, -0.049118, 0.18143, 0.036997, -0.22432, 0.20694, 0.058421, -0.10872),
    4: (38.764, -0.046105, 1.3238, -7.6257, 29.275, -64.22, 75.335, -36.678),
    5: (56.619, -0.23172, 0.56096, -3.9963, 16.497, -38.517, 47.659, -24.192),
    6: (-2.7737, -0.17444, -0.038413, 0.37854, -1.1199, 1.5887, -0.97555, 0.17475),
    7: (-8.6633, -0.076637, 0.11805, -0.18461, 0.18396, -0.09118, 0.021367, -0.0018954),
    8: (-1.0019, 0.25136, -0.25262, 0.24025, -0.13002, 0.040872, -0.0071647, 0.0005411),
    9: (-15.593, -0.09224, 0.038553, -0.0065895, 0.001039, -0.00022077, 3.1058e-05, -1.7039e-06),
    10: (-13.196, -0.087552, 0.043913, -0.019056, 0.0052651, -0.00090578, 8.7472e-05, -3.4362e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.227, 0.58, 1.5441),  # 1
    (4.541, 0.078, None),
    (188.524, 0.201, 1.6614),
    (6.258, 0.382, None),
    (-6.05, 0.252, 2.024),  # 5
    (-7.825, 0.327, None),
    (-5.671, 0.572, 1.5441),
    (-0.96, 0.311, None),
    (-2.629, 0.299, 1.5352),
    (1.518, 0.326, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.466, None),  # 12
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
