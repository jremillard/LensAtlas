"""Wide-angle lens, 5 elements, 2.31 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-19.294, 0.021438, -0.0029635, -7.6373e-05, 0.00025028, -4.888e-05, 3.7325e-06, 0.0),
    2: (-15.387, 0.035915, -0.022578, 0.014423, -0.0057353, 0.0013479, -0.0001294, 0.0),
    3: (-17.636, 0.085944, -0.49245, 1.3001, -1.9528, 1.547, -0.4909, 0.0),
    4: (-1.0, -0.22305, 0.41277, -1.0684, -0.033364, 5.7664, 1.0994e-09, 0.0),
    6: (-5.0421, -0.27007, 0.24827, -1.8226, 4.2753, -4.4923, 2.6374, 0.0),
    7: (-6.8061, -0.71823, 0.99708, -1.1837, 0.65122, -0.15998, 0.013063, 0.0),
    8: (-3.0504, -0.75406, 1.9242, -2.4653, 1.7253, -0.59844, 0.069185, 0.0),
    9: (-0.53839, -0.20101, 0.74025, -0.70063, 0.37339, -0.1092, 0.013533, 0.0),
    10: (-5.5305, -0.0026492, -0.048199, 0.034488, -0.014523, 0.0034848, -0.00042671, 2.0868e-05),
    11: (-0.69925, -0.079552, -0.024962, 0.02638, -0.01097, 0.002403, -0.00027839, 1.3439e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.97, 0.633, 1.544),  # 1
    (-2.106, 0.301, None),
    (-5.135, 0.489, 1.544),
    (29.371, 0.013, None),
    (0.0, 0.096, None),  # 5
    (4.211, 1.149, 1.544),
    (-0.97, 0.418, None),
    (-0.485, 0.34, 1.64),
    (-1.354, 0.149, None),
    (0.774, 0.673, 1.535),  # 10
    (1.57, 0.6, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.436, None),  # 13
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
