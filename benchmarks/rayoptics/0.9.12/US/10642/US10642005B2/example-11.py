"""Wide-angle lens, 4 elements, 1 mm, f/3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.0326049, -0.000173396, -0.00179759),
    4: (0.0, -0.0556346, 0.439405, -0.06297),
    5: (0.0, -0.447881, -0.0740999, -0.0723506),
    6: (0.0, -0.0669872, -0.0650344, -0.0107138),
    9: (0.0, -0.376689, -0.375298, -0.18281),
    10: (0.0, 0.0536738, -0.37772, 0.0709463),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.167, 0.35, 1.5311),  # 1
    (1.555, 0.99, None),
    (-6.566, 0.35, 1.5311),
    (1.8, 0.44, None),
    (1.238, 0.71, 1.585),  # 5
    (-1.087, 0.03, None),
    (0.0, 0.06, None),
    (0.0, 0.49, None),
    (17.298, 0.86, 1.5311),
    (-10.313, 0.67, None),  # 10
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
