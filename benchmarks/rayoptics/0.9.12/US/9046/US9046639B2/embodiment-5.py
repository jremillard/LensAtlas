"""Miniature camera lens, 5 elements, 1.795 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.09  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.22647, 0.0700574, -0.0382304, 0.141902, -0.0942417, -0.0911057, 0.161223, -0.061996),
    2: (0.0, 0.0362545, -0.227435, 1.0756, -1.15915, -0.0455816, 0.181374, 2.14491),
    3: (0.0, 0.171868, -0.0266885, 7.94102, -17.0676, 7.39468, 17.8491, 1144.98),
    4: (25.2478, 0.148814, 0.389027, 6.50316, -8.52154, 13.1915, 118.607, 2911.38),
    6: (0.0, -0.90436, -0.23146, 0.675566, -10.7328, 8.45393, 92.5065, -461.568),
    7: (-35.9378, -0.28269, 0.628344, -0.200508, 0.804516, -0.313176, -1.60531, -5.80542),
    8: (0.0, 0.0913976, 0.168068, -0.0498559, 0.00701687, -0.25698, 0.225395, 0.428616),
    9: (-1.94849, -0.301258, 0.53449, -0.272308, 0.20699, 0.475907, 0.0754172, -0.0681176),
    10: (-16.1189, -0.588825, 0.341816, 0.0704064, -0.141575, -0.0883004, 0.00435925, 0.0599481),
    11: (-4.52064, -0.370194, 0.282057, -0.136599, 0.0145296, 0.00426998, -0.000599459, 0.000417912),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.97938, 0.199, 1.535),  # 1
    (0.87561, 0.78, None),
    (0.79585, 0.29, 1.535),
    (5.32183, 0.08, None),
    (0.0, 0.242, None),  # 5
    (-2.55574, 0.16, 1.614),
    (3.75814, 0.016, None),
    (2.94552, 0.755, 1.485),
    (-0.82617, 0.354, None),
    (1.19189, 0.287, 1.535),  # 10
    (0.616, 0.278, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.1, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.1, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
# From surface 11, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
print(json.dumps(out))
