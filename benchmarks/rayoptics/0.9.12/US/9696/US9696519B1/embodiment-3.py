"""Wide-angle lens, 5 elements, 1.53 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.076  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-28.974, 0.29643, -0.21472, 0.1088, -0.028884, 0.0028959, 0.0, 0.0),
    2: (-90.0, 0.76545, -0.61991, 1.1538, -1.4394, 1.2542, 0.0, 0.0),
    4: (20.0, -0.27076, -0.3099, 0.6604, -6.835, 0.0, 0.0, 0.0),
    5: (-1.1003, -0.42096, -0.16826, 13.207, -62.038, 112.87, -80.175, 0.0),
    6: (-3.231, -1.2722, 5.4884, -10.259, 8.8313, -3.3043, 0.40348, 0.0),
    7: (-0.19457, -0.78879, 1.5941, -1.6685, 1.0163, -0.40366, 0.076169, 0.0),
    8: (-2.6496, -0.042643, -0.062078, 0.044639, 0.015325, -0.01595, 0.0042082, -0.0004557),
    9: (-0.93538, 0.88807, -2.2363, 3.6782, -3.5168, 1.7078, -0.3191, 0.0),
    10: (-34.941, -0.10295, -1.3177, 2.3456, -2.1004, 0.9328, -0.15584, 0.0),
    11: (-4.2829, -0.37312, 0.2576, -0.10807, 0.008743, 0.013967, -0.0061205, 0.0008089),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.154, 0.355, 1.535),  # 1
    (6.814, 0.967, None),
    (0.0, 0.025, None),
    (3.138, 0.626, 1.544),
    (-1.043, 0.035, None),  # 5
    (-3.893, 0.25, 1.535),
    (2.144, 0.142, None),
    (2.656, 0.997, 1.535),
    (-0.795, 0.035, None),
    (1.977, 0.283, 1.66),  # 10
    (0.647, 0.45, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.643, None),  # 13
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
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
