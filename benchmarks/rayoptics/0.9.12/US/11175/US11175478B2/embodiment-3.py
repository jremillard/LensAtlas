"""Miniature camera lens, 4 elements, 2.84 mm, f/1.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.9016, 0.037856, 0.15889, -0.40539, 0.65142, -0.65584, 0.3606, -0.08485),
    2: (-10.2466, -0.19064, 0.43132, -0.69877, 0.63136, -0.29098, 0.048284, 0.00043084),
    3: (-2.6754, -0.26322, 1.1025, -2.5797, 2.9548, -1.8325, 0.59999, -0.07927),
    4: (-4.475, 0.3666, -0.50154, 0.39572, -0.70166, 1.043, -0.70451, 0.17608),
    5: (-99.0, -0.47055, 1.6561, -3.8323, 5.1929, -4.1499, 1.8, -0.32979),
    6: (-21.1229, -0.95394, 2.3517, -4.3614, 5.0794, -3.5016, 1.3005, -0.19702),
    7: (-5.8176, -0.0091677, -0.12698, 0.096855, -0.030549, 0.0047226, -0.00033517, 7.8419e-06),
    8: (-67.1605, 0.29397, -0.44821, 0.31171, -0.12933, 0.031803, -0.0042406, 0.00023491),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6683, 0.3181, 1.62),  # 1
    (1.1403, 0.0875, None),
    (0.7508, 0.4341, 1.53),
    (1.3282, 0.7086, None),
    (13.0754, 0.3158, 1.53),  # 5
    (1.2308, 0.1495, None),
    (0.7426, 1.0443, 1.53),
    (3.0545, 0.2054, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5268, None),  # 10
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
print(json.dumps(out))
