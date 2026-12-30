"""Wide-angle lens, 6 elements, 0.71 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.035  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.4773, -0.13411, 0.031053, -0.016828, -0.029281, 0.040705, 3.2771e-08),
    3: (0.0, -0.17619, -0.0037491, -0.019761, 0.027758, -8.6189e-05, 0.0),
    4: (-0.2283, 0.55907, -1.1042, -0.47411, 0.17937, -5.7448e-06, 0.0),
    5: (-0.4343, 0.18223, -0.57944, -0.092563, 0.76351, 0.0, 0.0),
    6: (-27.0356, 0.22661, 1.0865, -4.1166, 14.752, 0.0, 0.0),
    8: (0.6342, -0.0079294, -2.3526, 24.617, -85.124, 0.0, 0.0),
    9: (-0.5923, -0.62805, 1.6939, -6.8364, 31.985, 0.0, 0.0),
    10: (0.0115, -0.049216, -3.1238, 9.5958, 27.631, 0.0, 0.0),
    11: (0.0, -0.55555, 0.41482, -0.088094, 1.7699, 0.0, 0.0),
    12: (-8.6483, 0.078739, -0.59737, 0.2058, -0.10726, 5.4105e-05, 0.0),
    13: (-2.9345, 0.36956, -0.93135, 0.63602, -0.20196, 3.6446e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (300.0, 0.3666, 1.544),  # 1
    (0.5432, 0.3963, None),
    (1.3598, 0.3, 1.544),
    (0.7779, 0.1283, None),
    (0.8094, 0.5799, 1.636),  # 5
    (3.8718, 0.2253, None),
    (0.0, 0.0352, None),
    (1.2622, 0.6285, 1.544),
    (-0.5978, 0.045, None),
    (-0.6318, 0.3, 1.636),  # 10
    (-2.7575, 0.09, None),
    (0.9297, 0.4387, 1.544),
    (6.1047, 0.1, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.4603, None),  # 15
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
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
