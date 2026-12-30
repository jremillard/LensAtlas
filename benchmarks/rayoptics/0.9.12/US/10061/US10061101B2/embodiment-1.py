"""Wide-angle lens, 6 elements, 0.67 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.034  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.3504, -0.099172, 0.028514, -0.029021, -0.042702, 0.039042, 9.8351e-13),
    3: (0.0, -0.13628, -0.011357, -0.057836, 0.016253, -8.6189e-05, 0.0),
    4: (-0.5881, 0.40363, -0.70194, 0.11299, 0.078625, -5.7448e-06, 0.0),
    5: (-0.207, 0.025415, -0.24421, -0.10293, 0.69314, 0.0, 0.0),
    6: (0.0, 0.33253, 1.6177, -4.1023, 18.028, 0.0, 0.0),
    8: (2.1806, 0.069218, -2.6313, 23.728, -84.116, 0.0, 0.0),
    9: (-0.3297, -0.79747, 1.2212, -4.5922, 26.859, 0.0, 0.0),
    10: (-0.0157, -0.027167, -3.5808, 6.9215, 28.714, 0.0, 0.0),
    11: (-4.6372, -0.38647, 0.38917, -0.043885, 1.6352, 0.0, 0.0),
    12: (-9.0932, 0.060865, -0.40903, 0.2457723, -0.038667, 5.41045e-05, 0.0),
    13: (0.0, 0.4027, -0.81912, 0.58324, -0.18875, 3.6446e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3574, 1.59),  # 1
    (0.5157, 0.4135, None),
    (1.2255, 0.3, 1.544),
    (0.9551, 0.1224, None),
    (0.8798, 0.6396, 1.635),  # 5
    (4.4368, 0.2213, None),
    (0.0, 0.03, None),
    (1.489, 0.5707, 1.544),
    (-0.6397, 0.04, None),
    (-0.6707, 0.3, 1.635),  # 10
    (-2.4218, 0.0507, None),
    (0.9891, 0.4866, 1.544),
    (14.409, 0.1, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.4595, None),  # 15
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
