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
    1: (-5.0974, 0.010313, 0.16838, -0.42457, 0.647, -0.65103, 0.36131, -0.088316),
    2: (-14.0282, -0.22983, 0.43024, -0.70205, 0.66227, -0.32437, 0.038316, 0.014125),
    3: (-2.8103, -0.27682, 1.0839, -2.568, 2.9383, -1.8225, 0.60063, -0.078394),
    4: (-3.4415, 0.36883, -0.61985, 0.53697, -0.74581, 1.0182, -0.71883, 0.18954),
    5: (-99.0, -0.3912, 1.619, -3.7969, 5.2135, -4.1476, 1.7926, -0.34092),
    6: (-321.0007, -1.026, 2.5039, -4.3996, 5.0747, -3.5019, 1.3085, -0.2021),
    7: (-7.0897, -0.073768, -0.36109, 0.5501, -0.37153, 0.13367, -0.024624, 0.0018246),
    8: (-2.1741, -0.18102, -0.065101, 0.13936, -0.087767, 0.028504, -0.0049132, 0.00035878),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.856, 0.3521, 1.62),  # 1
    (1.1889, 0.0825, None),
    (0.7246, 0.4287, 1.53),
    (1.2959, 0.5456, None),
    (46.8029, 0.6934, 1.53),  # 5
    (2.9571, 0.2246, None),
    (0.7666, 0.695, 1.53),
    (1.1956, 0.2603, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5078, None),  # 10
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
