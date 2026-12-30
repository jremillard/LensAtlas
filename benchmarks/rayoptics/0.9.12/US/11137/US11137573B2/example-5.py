"""Dot projector lens, 3 lenses, 3.54 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-14.0655, 0.040492, -0.06245, 0.38444, -0.24728, 0.23434),
    2: (0.6552, -0.18559, 0.31456, -0.10484, -0.05276, 0.43063),
    3: (-0.3305, 0.14242, 1.9738, -7.7372, 14.805, -16.9),
    4: (1.7314, 0.71021, 1.3595, -4.3531, 13.515, -19.659),
    5: (10.4945, -0.05376, 0.005637, -0.00853, -0.01852, 0.032693),
    6: (-0.0747, 0.001914, 0.000816, -0.0009, 0.000918, -0.00312),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1973, 0.5327, 1.68),  # 1
    (-1.5553, 0.5059, None),
    (-0.7541, 0.3, 1.55),
    (1.3646, 0.7639, None),
    (-4.5098, 0.6936, 1.57),  # 5
    (-0.9765, 0.05, None),
    (0.0, 1000.0, None),  # 7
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
