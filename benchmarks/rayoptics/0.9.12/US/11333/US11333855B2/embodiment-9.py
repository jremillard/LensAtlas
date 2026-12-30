"""Camera lens, 5 elements, 3.74 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2126, -0.0087109, 0.017758, -0.068614, 0.14862, -0.18254, 0.12387, -0.04446, 0.0077384, -0.00049383),
    2: (-90.351, -0.081514, 0.2022, 0.11057, -2.5003, 9.225, -17.256, 17.515, -9.0945, 1.8824),
    3: (97.1981, -0.20638, 0.70465, -2.2332, 6.1728, -11.35, 12.527, -7.8928, 2.6045, -0.34833),
    4: (2.8491, -0.13478, 0.23677, 0.81028, -6.1563, 18.647, -31.576, 30.541, -15.604, 3.2493),
    5: (-99.0, -0.14966, -0.098013, 0.93924, -4.1372, 10.371, -15.962, 14.763, -7.5332, 1.6557),
    6: (99.0, -0.12901, 0.0018854, -0.04046, 0.19848, -0.63839, 1.1033, -1.0368, 0.50818, -0.098937),
    7: (-99.0, -0.015503, -0.053656, 0.021497, 0.0038237, -0.026676, 0.021037, -0.0068587, 0.0010242, -5.8057e-05),
    8: (-3.5321, -0.048164, 0.019273, -0.0037401, 0.00023901, 7.5229e-07, -8.7171e-07, 4.6578e-08, -1.0491e-09, 8.9884e-12),
    9: (-43.3115, -0.62798, 0.48191, -0.18853, 0.041177, -0.0051864, 0.00039076, -1.7559e-05, 4.3816e-07, -4.7167e-09),
    10: (-6.0479, -0.31356, 0.29773, -0.21119, 0.11245, -0.042982, 0.011127, -0.0018377, 0.00017427, -7.2208e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5674, 0.7763, 1.546),  # 1
    (8.4426, 0.0832, None),
    (12.1005, 0.25, 1.666),
    (3.3012, 0.2929, None),
    (9.7853, 0.4309, 1.546),  # 5
    (3411.4325, 0.5167, None),
    (26.2478, 0.5824, 1.546),
    (-2.2084, 0.3273, None),
    (2.0866, 0.277, 1.536),
    (0.8178, 0.2561, None),  # 10
    (0.0, 0.21, 1.517),
    (0.0, 0.4973, None),  # 12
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
