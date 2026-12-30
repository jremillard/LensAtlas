"""Zoom lens, 8 elements, 5.06 mm, f/3.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.2422e-05, 2.39631e-08, -6.5821e-10, 3.80349e-12),
    5: (0.004, 0.00040351, -1.138e-05, 1.76519e-07, -9.01353e-10),
    6: (-0.098, -0.000195478, 1.6543e-05, -2.04581e-06, 3.1305e-08),
    10: (-0.062, -0.000709426, 1.45894e-05, -1.51869e-06, 3.20154e-07),
    11: (0.0, 0.000797676, 3.43174e-05, -2.71403e-06, 4.90147e-07),
    15: (0.0, -3.5423e-05, 1.63624e-05, -6.0437e-07, 9.1296e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (58.074, 0.8, 2.0017),  # 1
    (29.126, 0.1, None),
    (22.139, 2.59, 1.76802),
    (-78.668, 0.64, None),
    (-25.718, 0.87, 1.883),  # 5
    (5.522, 1.79, None),
    (10.009, 2.14, 1.94595),
    (26.958, 11.04, None),
    (0.0, 1.56, None),
    (5.426, 2.61, 1.58913),  # 10
    (-11.325, 0.1, None),
    (6.525, 1.54, 1.6968),
    (23.505, 0.8, 2.00069),
    (3.652, 2.77, None),
    (14.723, 2.07, 1.7433),  # 15
    (-65.589, 2.6, None),
    (0.0, 0.4, 1.54771),
    (0.0, 0.5, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.35, None),  # 20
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
