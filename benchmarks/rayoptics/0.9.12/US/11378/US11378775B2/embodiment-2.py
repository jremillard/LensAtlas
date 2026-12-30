"""Camera lens, 5 elements, 16.439 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.8363e-05, 7.3906e-06, -1.0729e-07, 0.0, 0.0, 0.0),
    2: (0.0, -0.00039287, 0.00017018, -1.3108e-05, 0.0, 0.0, 0.0),
    3: (-11.254, 0.0037449, -0.006248, 0.0022916, -0.00036772, 2.1826e-05, 0.0),
    4: (0.0, 0.045501, -0.024999, 0.0069076, -0.00090705, 3.8104e-05, 1.018e-06),
    5: (0.0, 0.021143, -0.012668, 0.0018083, 0.00030569, -9.2082e-05, 6.0773e-06),
    6: (0.0, -0.00027968, -0.0028025, -0.00011845, 0.00037203, -7.145e-05, 4.5193e-06),
    7: (0.0, -0.0011893, 0.0064305, -0.004424, 0.0016371, -0.00032134, 2.4943e-05),
    8: (-1.6304, 0.011861, -0.0055245, 0.0017742, -0.00019042, -2.3993e-05, 4.6819e-06),
    9: (5.2707, 0.0014485, -0.012074, 0.0062051, -0.0017497, 0.00025991, -1.7064e-05),
    10: (6.1276, -0.0087444, -0.00092532, 0.00079874, -0.00039218, 8.566e-05, -8.5218e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.8736, 4.598, 1.5439),  # 1
    (-57.1741, 1.33, None),
    (-3.4985, 0.488, 1.6606),
    (-19.0674, 0.546, None),
    (15.4276, 0.669, 1.6606),  # 5
    (-45.3972, 0.515, None),
    (-4.3454, 0.487, 1.615),
    (-4.2288, 0.05, None),
    (5.7136, 2.231, 1.5439),
    (5.9139, 0.5, None),  # 10
    (0.0, 6.0, 1.7725),
    (0.0, 1.833, None),
    (0.0, 0.21, 1.5168),
    (0.0, 1.05, None),  # 14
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
