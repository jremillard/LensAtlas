"""Miniature camera lens, 4 elements, 1.8 mm, f/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-21.9554, 0.21907, -3.2173, 25.939, -160.8, 613.6, -1425.8, 1957.3, -1457.0, 453.94),
    3: (-82.8705, 1.3184, -14.621, 80.873, -299.77, 716.41, -1086.2, 1010.2, -525.11, 116.64),
    4: (-99.0, -0.64539, 0.2315, 5.3091, -23.339, 52.01, -64.903, 45.161, -16.224, 2.3126),
    5: (-4.3224, -0.078, -0.043786, -1.3352, 10.97, -28.672, 37.574, -27.131, 10.326, -1.6172),
    6: (-99.0, 0.85573, -1.5418, 2.7713, -4.1868, 4.7602, -3.8805, 2.1664, -0.74721, 0.11851),
    7: (-4.3848, -0.22313, 0.099351, 2.8969, -11.798, 25.579, -33.244, 25.687, -10.917, 1.969),
    8: (-2.263, 0.10339, 0.7062, -6.1577, 20.661, -40.226, 47.161, -32.653, 12.245, -1.91),
    9: (-2.5872, 0.63495, -1.5747, 3.3558, -6.1184, 7.3142, -5.3268, 2.2607, -0.50659, 0.045243),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0274, None),  # 1
    (1.71, 0.3298, 1.53),
    (1.53, 0.1695, None),
    (-5.6, 0.4813, 1.63),
    (-0.833, 0.03, None),  # 5
    (16.6086, 0.5956, 1.53),
    (1.3629, 0.3042, None),
    (1.2771, 0.33, 1.63),
    (2.49, 0.4182, None),
    (0.0, 0.25, 1.51),  # 10
    (0.0, 0.2265, None),  # 11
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
