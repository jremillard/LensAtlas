"""Miniature camera lens, 3 elements, 4.501 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.58907, -0.089297, -0.137341, 0.138807, -0.534763),
    3: (-4.01601, -0.257713, 0.154343, -0.33349, 0.203944),
    4: (-3.50642, -0.556975, 0.943454, -1.28937, 0.748294),
    5: (-1.92013, -0.0666755, 0.129249, -0.0604606, 0.0121338),
    6: (-4.99574, -0.0190402, 0.00399856, -3.29057e-05, -6.85647e-05),
    7: (-0.78917, -0.032342, -0.00193826, 0.00112646, -0.000116186),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (1.985, 1.25, 1.58913),
    (-1.609, 0.23, None),
    (-0.867, 1.0, 1.81474),
    (-5.485, 0.48, None),  # 5
    (1.496, 1.4, 1.49171),
    (3.07, 1.54, None),  # 7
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
