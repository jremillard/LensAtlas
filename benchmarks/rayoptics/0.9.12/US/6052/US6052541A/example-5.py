"""Viewfinder for a compact camera, 5 parts, magnification 0.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.004777, -0.0002266, 0.0),
    2: (0.0, 0.005356, -0.0004178, 0.0),
    4: (0.0, -0.0009205, 2.315e-05, 0.0),
    5: (0.0, 0.00203, -4.067e-05, 7.186e-06),
    10: (0.0, -9.653e-05, -9.117e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-14.74, 1.5, 1.4917),  # 1
    (7.037, 4.02, None),
    (0.0, 4.0, None),
    (13.19, 3.5, 1.49171),
    (-4.309, 1.5, None),  # 5
    (0.0, 14.0, 1.5709),
    (-18.0, 2.0, None),
    (0.0, 25.0, 1.5709),
    (0.0, 0.2, None),
    (27.63, 2.5, 1.49171),  # 10
    (-14.37, 0.0, None),  # 11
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
out["f2_over_f1"] = None  # this program cannot calculate it
out["D_over_f1"] = None  # this program cannot calculate it
out["fe_over_R7"] = None  # this program cannot calculate it
print(json.dumps(out))
