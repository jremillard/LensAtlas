"""Telephoto lens, 3 elements, 29.41 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-99.0, 0.00017881, 0.0011728, -0.00020013, 8.2713e-06, 1.6728e-06, -2.7633e-07, 1.8031e-08, -5.673e-10, 7.0795e-12),
    2: (58.5816, 0.00091936, 0.0016321, -0.0003543, 3.325e-05, -6.6698e-07, -1.4724e-07, 1.4092e-08, -5.1236e-10, 6.9254e-12),
    4: (-2.7574, 0.001969, 0.00043563, -0.00017686, 3.1568e-05, -3.3279e-06, 2.1598e-07, -8.4587e-09, 1.835e-10, -1.6967e-12),
    5: (-0.9881, -0.0015624, 0.00033826, -0.00012803, 3.0433e-05, -4.3993e-06, 3.8571e-07, -1.9995e-08, 5.6328e-10, -6.6506e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (673.4361, 0.3162, 1.546),  # 1
    (-35.3159, 0.5664, None),
    (0.0, 0.025, None),
    (4.4688, 1.6015, 1.666),
    (2.9374, 1.4988, None),  # 5
    (9.3803, 1.0921, 1.642),
    (1000.0, 5.692, None),
    (0.0, 0.21, 1.517),
    (0.0, 19.143442, None),  # 9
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
