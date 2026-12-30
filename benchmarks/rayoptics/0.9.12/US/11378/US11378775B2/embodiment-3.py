"""Camera lens, 5 elements, 16.533 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.3007e-05, 7.0614e-06, -4.7619e-07, 0.0, 0.0, 0.0),
    2: (0.0, -6.4283e-05, 5.6494e-05, -8.2921e-06, 0.0, 0.0, 0.0),
    3: (-10.862, 0.007168, -0.0089927, 0.0031817, -0.00050425, 2.891e-05, 0.0),
    4: (0.0, 0.044715, -0.021906, 0.0043028, -8.1889e-05, -6.1647e-05, 3.8884e-06),
    5: (0.0, 0.012997, -0.0026397, -0.0031795, 0.001439, -0.00018965, 6.2731e-06),
    6: (0.0, -0.0050769, 0.007569, -0.0073717, 0.0027639, -0.00046618, 3.1374e-05),
    7: (0.0, 0.002808, 0.006954, -0.008173, 0.003742, -0.00080178, 6.6348e-05),
    8: (-1.7135, 0.016467, -0.011647, 0.005183, -0.0011326, 9.9078e-05, -1.3234e-06),
    9: (5.1028, 0.0047754, -0.015056, 0.0080189, -0.0023495, 0.0003463, -2.103e-05),
    10: (5.3531, -0.011425, -0.00057153, 0.00067, -0.00032326, 6.4624e-05, -5.6272e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.9599, 4.553, 1.5439),  # 1
    (-48.664, 1.535, None),
    (-3.533, 0.276, 1.6606),
    (-18.8333, 0.272, None),
    (18.5184, 1.198, 1.6606),  # 5
    (-55.0356, 0.493, None),
    (-4.5524, 1.076, 1.615),
    (-4.2366, 0.081, None),
    (5.7382, 2.068, 1.5439),
    (5.8046, 0.5, None),  # 10
    (0.0, 6.0, 1.7725),
    (0.0, 1.841, None),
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
