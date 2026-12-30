"""Miniature camera lens, 5 elements, 2.44 mm, f/2.289. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-169.59, 0.13905, -1.4753, 2.0495, 44.141, -506.25, 2637.7, -7518.1, 11185.0, -6720.7),
    2: (-473350.0, -0.34618, 0.52685, -9.2451, 68.93, -300.24, 768.68, -1082.9, 682.35, -65.973),
    3: (32.47, -0.25094, 0.28633, -2.8678, 12.906, -41.096, 88.408, -113.46, 75.808, -19.715),
    4: (-119.83, -0.48794, 0.65201, 1.5607, -15.148, 47.405, -85.29, 92.133, -54.795, 13.678),
    5: (1.0529, -1.3294, 3.2466, 2.9309, -34.514, 93.711, -140.77, 126.91, -64.244, 14.057),
    6: (-93.167, -0.7707, 1.884, -3.1921, 3.3403, -1.9267, 0.50293, -0.07742, 0.07152, -0.026483),
    7: (-50.477, 0.81278, -1.8802, 2.9184, -3.2933, 2.5306, -1.2489, 0.36371, -0.051655, 0.0018197),
    8: (-2.7681, 0.30124, -0.10335, -0.031038, -0.15853, 0.29458, -0.21416, 0.086985, -0.020014, 0.0020164),
    9: (-2.6419, -0.17056, 0.16269, -0.1938, 0.11359, -0.029826, 0.0013682, 0.0010723, -0.00023949, 1.6136e-05),
    10: (-3.2183, 0.049932, -0.12619, 0.089937, -0.03683, 0.0096599, -0.0016479, 0.000177, -1.0872e-05, 2.9113e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.015, 0.302, 1.5444),  # 1
    (-353.138, 0.218, None),
    (5.141, 0.658, 1.5444),
    (-5.141, 0.23, None),
    (-1.498, 0.318, 1.67),  # 5
    (-3.975, 0.032, None),
    (-1.962, 0.496, 1.5444),
    (-0.971, 0.03, None),
    (0.843, 0.528, 1.5346),
    (0.605, 0.872, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.219, None),  # 12
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
