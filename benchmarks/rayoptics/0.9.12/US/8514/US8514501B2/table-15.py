"""Miniature camera lens, 5 elements, 3.27 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-7.63822, 0.386548, -0.732756, 1.40021, -2.26714, 0.299136, 0.189622, 0.0),
    3: (-21.442, -0.0582201, -0.373868, 0.171368, -0.588116, -2.4912, 1.41639, 0.0),
    4: (-9.13381, 0.0825835, -0.343371, 0.735777, -3.5906, 5.14231, -4.51671, 0.0),
    5: (-30.0, 0.0597502, -0.301626, 1.23716, -3.40825, 2.9154, -1.14527, 0.0),
    6: (-30.0, -0.734152, 0.822841, -4.79086, 11.2293, -9.84283, 0.0, 0.0),
    7: (-2.74808, -0.488822, 0.865238, -3.33642, 8.03414, -9.83531, 6.63131, -2.04704),
    8: (-11.6251, -0.259046, 0.52326, -1.19947, 1.41969, -0.513982, -0.11281, 0.0),
    9: (-3.67583, -0.374086, 0.472975, -0.572218, 0.420335, -0.104367, 0.0, 0.0),
    10: (0.0, -0.34967, 0.149778, -0.0124644, -0.0323584, 0.0247749, -0.00518055, 0.0),
    11: (-6.01808, -0.220257, 0.151627, -0.0856666, 0.0306676, -0.00625686, 0.000550505, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.112, None),  # 1
    (1.33012, 0.533, 1.535),
    (-3.4286, 0.068, None),
    (-1.9618, 0.24, 1.614),
    (-28.9687, 0.292, None),  # 5
    (22.4719, 0.24, 1.583),
    (8.1825, 0.281, None),
    (-1.74257, 0.59, 1.535),
    (-0.79646, 0.208, None),
    (7.8619, 0.415, 1.535),  # 10
    (0.95035, 0.6, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.311, None),  # 13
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
