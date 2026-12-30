"""Projection lens, 4 elements, 175.12 mm, f/1.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.383e-08, 5.03442e-12, -4.2233e-16, -8.86129e-21),
    6: (21.7388, 6.13605e-08, -4.65162e-13, 2.59334e-16, -1.85397e-21),
    7: (-0.000656108, -1.7793e-07, 4.72538e-11, 2.80098e-16, -1.73093e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 4.0, 1.49305),  # 1
    (0.0, 153.0, None),
    (169.696, 32.0, 1.51841),
    (-319.839, 0.5, None),
    (1357.277, 8.0, 1.49305),  # 5
    (-785.255, 175.0, None),
    (-84.141, 4.0, 1.5871),
    (-91.5, 10.21, 1.4058),
    (0.0, 10.0, 1.54),
    (0.0, -0.04466422, None),  # 10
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
