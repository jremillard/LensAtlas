"""Miniature camera lens, 5 elements, 6.812 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.0001525, 0.0003361, -3.163e-05, 6.801e-06, 0.0, 0.0),
    2: (-1.362, 0.009231, -0.005031, 0.003173, -0.000914, 0.0001019, 0.0),
    3: (-25.0742, 0.007532, -0.004112, 0.001242, -0.0003085, 0.0, 0.0),
    4: (-1.2197, -0.02555, 0.01168, -0.004839, 0.001154, -0.0001348, 0.0),
    5: (0.0, -0.007349, 0.002208, -5.325e-05, 6.891e-05, -2.073e-05, 0.0),
    6: (0.0, -0.0008877, -0.0005675, -0.0004947, 0.0002066, -8.508e-06, 0.0),
    7: (0.1031, 0.0276, -0.001404, -0.000148, 3.618e-05, -4.414e-06, 0.0),
    8: (-2.3623, 0.00173, 0.001125, 1.111e-05, -4.242e-05, 1.621e-06, 1.555e-07),
    9: (0.8808, -0.01622, 0.001204, -3.666e-05, 0.0, 0.0, 0.0),
    10: (-5.5167, -0.00731, 0.0005922, -4.202e-05, 1.567e-06, -2.419e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-99.0, 1.056, 1.5346),  # 1
    (-6.6, 0.8462, None),
    (5.71, 0.8991, 1.634),
    (2.7193, 0.2696, None),
    (5.8214, 0.8862, 1.5346),  # 5
    (-7.3376, 1.9111, None),
    (-2.8103, 0.6306, 1.5346),
    (-1.7782, 0.179, None),
    (7.062, 1.6852, 1.5346),
    (2.0338, 0.7, None),  # 10
    (0.0, 0.3, 1.5167),
    (0.0, 1.2188, None),  # 12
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
