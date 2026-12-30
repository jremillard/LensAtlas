"""Infrared projection lens, 4 elements, 4.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.88505, -0.031652, 0.0028551, 0.043129, -0.18161, 0.0, 0.0),
    4: (-42.96, 0.19349, -0.046447, -0.23073, 0.031149, 0.0, 0.0),
    5: (11.819, 0.39062, -0.33693, 2.1257, -3.8528, 3.706, 0.0),
    6: (-8.3987, 0.094515, -1.0861, 8.0517, -11.576, 2.3601, 0.0),
    7: (-3.5142, -2.7674, 11.256, 26.507, -531.41, 1321.4, 517.95),
    8: (-14.382, 6.7752, -54.368, 675.06, -4391.2, 11235.0, -9190.3),
    9: (48.232, 0.16746, -1.2985, 6.6627, -12.881, 6.2733, 0.0),
    10: (-0.60709, -0.21341, 1.5185, -8.3326, 17.484, -14.008, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.188, None),  # 1
    (0.0, -0.188, None),
    (1.25, 0.598, 1.6809),
    (-2.107, 0.031, None),
    (2.738, 0.33, 1.6112),  # 5
    (0.881, 0.487, None),
    (-1.123, 0.231, 1.6112),
    (0.575, 0.52, None),
    (-5.86, 0.64, 1.6112),
    (-0.774, 0.499, None),  # 10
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
