"""Projection lens, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.0287398, -0.00102343, 0.000173097, -8.55419e-05, 7.0632e-06, -1.7981e-06, 8.63567e-07, -1.45276e-07, 1.03549e-08, -2.72319e-10),
    2: (-1.0, 0.0168641, 0.00521021, -0.000875568, -3.37791e-05, 4.40447e-06, 1.29584e-07, 2.67821e-07, -5.95356e-08, 4.42969e-09, -1.09137e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.437, 1.34, 1.491),  # 1
    (-13.212, 4.6, None),
    (46.534, 0.45, 1.804),
    (2.907, 2.82, None),
    (0.0, 5.35, 1.5163),  # 5
    (0.0, 0.69, None),
    (14.206, 2.02, 1.8467),
    (-3.305, 0.01, None),
    (-3.368, 0.64, 1.8348),
    (2.054, 0.01, None),  # 10
    (2.058, 1.12, 1.4875),
    (-4.818, 0.64, None),
    (0.0, 1.51, None),
    (21.199, 1.28, 1.497),
    (-3.88, 0.11, None),  # 15
    (9.683, 0.32, 1.8467),
    (3.305, 0.01, None),
    (3.316, 1.71, 1.5163),
    (-6.258, 5.26, None),
    (0.0, 0.56, 1.4875),  # 20
    (0.0, -0.02618677, None),  # 21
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
