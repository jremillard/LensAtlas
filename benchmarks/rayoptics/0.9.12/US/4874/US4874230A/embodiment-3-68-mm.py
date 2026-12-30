"""Zoom lens, 7 elements, 68 mm, f/5.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.0, -0.00371996, 3.4091e-05, -4.55367e-06, -1.95646e-06, -1.52837e-07, -4.98309e-09, 5.41664e-09, -1.80826e-10, -7.28195e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.782, 2.43, 1.7725),  # 1
    (36.709, 1.03, None),
    (-34.887, 1.0, 1.80518),
    (-90.237, 1.41, None),
    (16.553, 1.0, 1.76182),  # 5
    (12.451, 1.19, None),
    (389.107, 1.48, 1.60311),
    (-28.382, 1.0, None),
    (0.0, 1.04, None),
    (-204.608, 3.0, 1.4059),  # 10
    (-52.996, 4.73, None),
    (-19.019, 3.34, 1.717),
    (-15.005, 4.23, None),
    (-14.10555, 1.6, 1.60311),
    (-128.506, 29.46879, None),  # 15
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
