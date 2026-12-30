"""Miniature camera lens, 7 elements, 4.77 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.43271, -0.006736, 0.011231, -0.012117, -0.0043429, 0.013167, -0.0055323),
    3: (-10.144, -0.096166, 0.079768, -0.016616, -0.015309, 0.016502, -0.0080878),
    4: (0.0, -0.089886, 0.10015, -0.03557, -0.00428, 0.0085799, -0.0054479),
    5: (-1.0, -0.025711, 0.028035, -0.022133, 0.0055664, -0.0031647, 0.00058623),
    6: (-6.8347, -0.031996, -0.020165, -0.0066237, -0.0011782, 0.0, 0.0),
    7: (-2.2884, -0.055759, 0.0016019, -0.0089913, 0.0017552, 0.0, 0.0),
    8: (-19.782, -0.025055, 0.0011191, -0.0010895, -0.00024391, 0.00019517, 4.3996e-05),
    9: (-20.0, 0.024901, -0.056742, 0.010915, 0.0014093, -0.00015342, -7.6618e-06),
    10: (-12.279, 0.087468, -0.11241, 0.067537, -0.028202, 0.0079735, -0.0010523),
    11: (-1.0, -0.0014278, -0.030796, 0.020747, -0.0074854, 0.0016382, -0.0001614),
    12: (-7.4621, 0.036249, -0.021733, -0.00033241, 0.0012865, -0.00028909, 1.9534e-05),
    13: (-6.1424, -0.00083522, 0.011932, -0.011756, 0.0033281, -0.00041769, 2.3168e-05),
    14: (-1.1322, -0.028848, -0.013697, 0.0053934, -0.00090001, 0.00010536, -5.9314e-06),
    15: (-6.056, -0.029529, 0.0041553, -0.00039542, 1.6252e-05, -2.1557e-07, 2.4365e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.24, None),  # 1
    (2.64, 0.567, 1.544),
    (15.733, 0.058, None),
    (46.28, 0.27, 1.608),
    (8.093, 0.183, None),  # 5
    (2.446, 0.186, 1.608),
    (2.271, 0.29, None),
    (19.686, 0.66, 1.544),
    (-3.345, 0.053, None),
    (-13.94, 0.3, 1.608),  # 10
    (6.673, 0.492, None),
    (-40.234, 0.946, 1.544),
    (-1.745, 0.451, None),
    (-10.057, 0.6, 1.514),
    (1.55, 0.6, None),  # 15
    (0.0, 0.175, 1.517),
    (0.0, 0.472, None),  # 17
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
