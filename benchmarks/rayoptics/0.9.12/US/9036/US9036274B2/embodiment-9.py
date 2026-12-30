"""Miniature camera lens, 5 elements, 1.89 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.13182, 0.042012, 0.51113, -1.8422, 2.7855, -9.8802, -11.61, 0.0),
    3: (-25.381, -0.035972, 0.027515, 0.94271, -4.2968, 7.0708, 1.6109, 0.0),
    4: (-19.405, -0.78978, 0.088031, 1.6001, -7.5918, -3.3849, -2.3903, 0.0),
    5: (-20.441, -0.84489, 0.19961, -0.62181, -1.6848, -3.1747, 2.4239, 0.0),
    6: (-71.686, -0.39244, -0.7284, -0.29056, 0.84784, 0.91783, -1.7672, 3.7031),
    7: (-0.24659, -0.12426, 0.49261, -0.71571, 0.95381, 3.4176, 1.2041, 0.0),
    8: (-3.048, -0.3337, -0.48564, 1.8523, -0.87791, 2.0027, 2.5977, -4.7001),
    9: (-0.86551, 0.64475, -0.84627, 0.34763, 0.78004, 0.23063, -0.10771, 0.25044),
    10: (-6.2122, -0.48907, 0.11022, -0.12076, -0.0078298, 0.10663, 0.1611, 0.0),
    11: (-4.25, -0.30487, 0.13834, -0.067214, 0.0057047, 0.0031044, 0.00035523, -0.12647),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.065, None),  # 1
    (1.057, 0.277, 1.514),
    (3.165, 0.102, None),
    (-40.883, 0.22, 1.614),
    (2.261, 0.064, None),  # 5
    (3.203, 0.382, 1.535),
    (-1.03, 0.199, None),
    (-0.485, 0.24, 1.614),
    (-0.622, 0.03, None),
    (0.586, 0.24, 1.53),  # 10
    (0.473, 0.4, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.343, None),  # 13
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
