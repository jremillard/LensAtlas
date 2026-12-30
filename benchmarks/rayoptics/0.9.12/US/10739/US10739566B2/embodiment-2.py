"""Miniature camera lens, 5 elements, 3.203 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.88889, -0.059892, 0.29371, -2.1176, 8.8338, -23.943, 40.679, -42.039, 23.975, -5.8222),
    2: (-2.4422, 0.042105, -0.61209, 5.433, -30.583, 105.31, -226.33, 294.24, -211.14, 64.125),
    3: (4.6276, -0.017976, -0.81042, 8.8202, -63.644, 285.72, -807.0, 1389.3, -1331.2, 544.66),
    4: (-4.7858, -0.42, 1.9082, -9.3322, 31.749, -72.106, 97.521, -63.013, 1.9197, 12.769),
    5: (-16.033, -0.64481, 2.5794, -11.863, 40.131, -94.081, 138.57, -114.73, 42.083, -2.0141),
    6: (21.984, -0.21638, 0.37431, -0.91403, 1.9978, -3.3213, 3.7312, -2.5803, 0.98205, -0.15711),
    7: (-5.4399, -0.089617, -0.07483, 0.019582, 0.34465, -0.53105, 0.32939, -0.04989, -0.035592, 0.012089),
    8: (-0.98846, 0.10641, -0.21736, 0.31294, -0.32048, 0.21388, -0.062232, -0.0044589, 0.0062151, -0.00093865),
    9: (-90.0, -0.3003, 0.2446, -0.11675, 0.037469, -0.0084474, 0.0013596, -0.00015182, 1.0565e-05, -3.4156e-07),
    10: (-6.2657, -0.15283, 0.1015, -0.048294, 0.015935, -0.0036285, 0.00055635, -5.4856e-05, 3.1551e-06, -8.0753e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.416, 0.474, 1.5445),  # 1
    (3.851, 0.319, None),
    (-6.473, 0.385, 1.8059),
    (-2.49, 0.03, None),
    (-7.59, 0.347, 1.6713),  # 5
    (5.94, 0.387, None),
    (-2.711, 0.843, 1.615),
    (-0.993, 0.175, None),
    (5.845, 0.475, 1.6448),
    (1.008, 0.3, None),  # 10
    (0.0, 0.11, 1.516),
    (0.0, 0.575, None),  # 12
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
