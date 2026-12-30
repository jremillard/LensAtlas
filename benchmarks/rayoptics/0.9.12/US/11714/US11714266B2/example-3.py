"""Dot projector lens, 3 lenses, 4.5 mm, NA 0.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.43734, -1.7212, 9.6981, -33.003, 59.778, -51.63, 15.061),
    2: (-0.022, 0.47602, -1.945, 21.787, -140.74, 454.95, -747.3, 505.04),
    3: (-4.3304, 1.1546, -7.6304, 43.724, -460.64, 3001.4, -10016.0, 13697.0),
    4: (0.0, 1.892, 0.3519, -59.719, 515.82, -2030.9, 3835.6, -2800.7),
    5: (1.0143, -0.035628, 0.25174, -3.5535, 20.147, -61.586, 94.448, -58.285),
    6: (-0.5063, -0.028717, -0.0075826, -0.045109, 0.087442, -0.12221, 0.082861, -0.026448),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0933, 0.6217, 1.63),  # 1
    (-3.8958, 0.3413, None),
    (-1.0038, 0.28, 1.63),
    (1.4374, 0.8878, None),
    (-1.7029, 1.0992, 1.79),  # 5
    (-1.1984, -0.2, None),
    (0.0, 700.0, None),  # 7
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
