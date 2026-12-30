"""Projection lens for a microparticle device, 5 elements, 17.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.86  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (5.04275, 0.0, 0.0),
    3: (-12.90792, 0.0, 0.0),
    10: (-5.70823, 6.02e-07, -2.59e-09),
    11: (-1.438124, 5.93e-08, -7.88e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6, None),  # 1
    (-8.62136, 7.003081, 1.72),
    (-20.4833, 0.492507, None),
    (11.67706, 6.999496, 1.73),
    (233.4015, 2.1894, None),  # 5
    (0.0, 2.706467, None),
    (-8.19784, 2.146288, 1.78),
    (59.29547, 5.736609, 1.68),
    (-17.3499, 0.1, None),
    (24.58653, 6.368737, 1.53),  # 10
    (-16.1125, 102.0622, None),  # 11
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
