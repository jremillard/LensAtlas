"""Infrared lens, 4 elements, 1.83 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-2.0596, 0.75305, -1.521, 3.0399, -0.86984, 0.0, 0.0, 0.0),
    3: (0.43075, 1.0058, 0.1927, -5.7916, 22.768, 0.0, 0.0, 0.0),
    4: (99.0, -0.63512, 0.64212, -4.1628, 4.8426, 13.024, 0.0, 0.0),
    5: (99.0, -0.97949, 1.4516, -4.0285, 7.9359, -9.5981, 4.9403, 0.0),
    6: (-2.8915, -0.31786, 0.026786, -0.067924, -0.47259, 0.78124, -0.28424, 0.0),
    7: (-0.90835, 0.32093, -0.54348, 0.45296, -0.2178, 0.026593, 0.015174, 0.0),
    8: (-2.1659, -0.032352, -0.17156, 0.35531, -0.23322, 0.070004, -0.0082173, 0.0),
    9: (-2.1405, 0.023604, -0.080987, 0.063378, -0.01351, -0.0072503, 0.0044047, -0.00065667),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.082, None),  # 1
    (-0.796, 0.239, 1.536),
    (-0.902, 0.036, None),
    (-21.848, 0.553, 1.535),
    (-70.337, 0.44, None),  # 5
    (1.99, 1.161, 1.535),
    (-0.824, 0.429, None),
    (-0.466, 0.706, 1.641),
    (-0.75, 0.937, None),  # 9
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
print(json.dumps(out))
