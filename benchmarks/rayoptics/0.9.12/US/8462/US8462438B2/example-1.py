"""Projection lens, 7 elements, 1 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.042587, 0.90505, -1.7954, 1.5571, 0.029342, -2.8488, 3.9593, -1.7344),
    2: (-1.0, 0.20816, -0.32884, 1.8767, -3.8663, 0.89353, 3.5654, -5.7169, 3.0627),
    3: (0.0, 0.0, -0.5166, -0.25239, 0.50526, 0.56154, 0.014494, -0.45202, -0.18101),
    4: (-1.0, 0.0, -0.42206, 0.48631, -0.12231, 0.047472, 1.1832, 1.4333, -2.1683),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.991, 0.14, 1.491),  # 1
    (1.085, 0.39, None),
    (-12.536, 0.09, 1.491),
    (4.375, 1.05, None),
    (4.059, 0.25, 1.7432),  # 5
    (-2.724, 1.7, None),
    (0.0, 0.33, None),
    (-2.441, 0.06, 1.8467),
    (3.381, 0.1, None),
    (-7.815, 0.23, 1.713),  # 10
    (-1.669, 0.01, None),
    (2.527, 0.42, 1.4875),
    (-2.567, 0.01, None),
    (2.075, 0.33, 1.4875),
    (-26.516, 0.54, None),  # 15
    (0.0, 1.54, 1.5163),
    (0.0, -0.004213471, None),  # 17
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
