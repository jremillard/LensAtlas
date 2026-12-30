"""Miniature camera lens, 3 elements, 3.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1718, 0.010254, 0.030138, -0.031064, -0.16727, 2.2603, -8.474, 16.178, -15.686, 6.2594),
    2: (10.6865, 0.017691, -0.10452, 1.2123, -8.7076, 38.492, -106.62, 180.09, -169.31, 68.147),
    3: (-99.0, -0.80842, 7.7994, -87.707, 784.8, -5258.2, 23632.0, -65712.0, 99793.0, -61409.0),
    4: (50.0, 0.48225, 0.6703, -18.222, 219.24, -1717.8, 8538.1, -25903.0, 43625.0, -31188.0),
    5: (-99.0, 0.055793, -0.24684, 1.7817, -7.1271, 17.385, -24.781, 19.027, -6.2447, 0.18396),
    6: (50.0, -0.071242, 0.1103, -1.3744, 6.7488, -19.091, 32.878, -33.786, 18.989, -4.4811),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.981, 0.6128, 1.53),  # 1
    (3.1953, 0.7231, None),
    (-2.3592, 0.24, 1.62),
    (41.5979, 0.6052, None),
    (-9.832, 0.2932, 1.53),  # 5
    (17.6092, 0.4153, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4, None),  # 8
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
