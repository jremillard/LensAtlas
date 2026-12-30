"""Zoom lens, 7 elements, 68 mm, f/5.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.0, -0.012891, 0.000239566, -0.000112052, 4.52586e-06, 1.62802e-06, -1.38921e-07, -2.28338e-09, -5.74513e-10, 8.03253e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.356, 2.29, 1.7725),  # 1
    (31.466, 1.1, None),
    (-27.378, 1.0, 1.80518),
    (-91.855, 0.91, None),
    (14.317, 0.95, 1.76182),  # 5
    (10.478, 1.24, None),
    (111.49, 1.67, 1.54072),
    (-21.43, 1.0, None),
    (0.0, 1.02, None),
    (796.648, 2.67, 1.4059),  # 10
    (-12.102, 0.75, None),
    (-9.743, 3.01, 1.5927),
    (-10.067, 3.06, None),
    (-11.5085, 1.3, 1.60311),
    (-1912.072, 33.64185, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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
