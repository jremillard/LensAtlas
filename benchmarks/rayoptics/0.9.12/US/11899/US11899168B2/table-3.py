"""Miniature camera lens, 3 elements, 4.19 mm, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0104, 0.0179, -0.138, 0.659, -2.78, 6.42, -9.24, 7.51, -2.97, 0.349),
    2: (18.9704, -0.463, 1.05, -16.9, 90.1, -246.0, 390.0, -362.0, 181.0, -36.8),
    3: (-99.0, -0.151, 1.52, -17.6, 93.3, -257.0, 403.0, -349.0, 138.0, -9.75),
    4: (99.0, 0.225, 0.992, -7.62, 51.8, -210.0, 536.0, -850.0, 775.0, -311.0),
    5: (-77.7011, -1.75, 8.8, -39.8, 126.0, -274.0, 404.0, -383.0, 211.0, -51.7),
    6: (-99.0, -0.383, 0.812, -1.84, 2.8, -2.87, 1.94, -0.839, 0.21, -0.0231),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3048, 0.82, 1.55),  # 1
    (4.0582, 0.0627, None),
    (3446.9725, 0.2635, 1.65),
    (-39.602, 1.3902, None),
    (-1.6982, 0.6049, 1.54),  # 5
    (14.0395, 0.272, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2968, None),  # 8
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
