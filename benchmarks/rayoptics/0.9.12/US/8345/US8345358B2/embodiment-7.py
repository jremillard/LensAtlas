"""Miniature camera lens, 5 elements, 4.94 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.81699, -0.00838848, 0.000650289, -1.95971e-05, 0.0, 0.0),
    2: (-0.799108, -0.00398687, -0.000698718, -0.000101062, 5.42089e-05, -1.88383e-07),
    3: (4.02921, 0.00211172, -0.000640156, 0.000154584, -1.62189e-05, 0.0),
    4: (42.2417, -0.0157199, 0.0085015, -0.000217998, -0.000437722, -2.37402e-13),
    6: (-79.4408, 0.00974631, -0.00518712, 0.0047637, -0.00131052, -2.49024e-13),
    7: (-7.25028, 0.00354863, -0.0107124, 0.00142456, -6.58582e-05, -1.1531e-06),
    9: (-11.385, 0.00777099, -0.0135244, 0.00192033, -0.000167746, -8.528e-13),
    10: (-46.701, 0.0104391, -0.00640507, 0.00161191, -0.000225502, 1.32289e-05),
    11: (-11.7351, 0.00257142, -5.98586e-05, 1.3589e-05, -4.31544e-07, 0.0),
    12: (-3.13327, -0.00103347, 0.000164829, 2.14296e-07, 9.49148e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.9891, 0.5, 1.544),  # 1
    (1.40223, 1.494, None),
    (5.616, 2.23, 1.634),
    (24.0792, 0.035, None),
    (0.0, -0.005, None),  # 5
    (6.5303, 3.0, 1.535),
    (-2.99853, -0.245, None),
    (0.0, 0.397, None),
    (-3.8158, 0.3, 1.634),
    (6.5796, 0.882, None),  # 10
    (5.0106, 3.0, 1.544),
    (-4.9001, 4.0, None),
    (0.0, 0.3, 1.516),
    (0.0, 2.849, None),  # 14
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
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
