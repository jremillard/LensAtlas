"""Wide-angle lens, 6 elements, 2.69 mm, f/2.4393. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.817, 0.197, -0.122, 0.072, -0.02, -0.009, 0.012, -0.005, 0.001, 0.0),
    2: (-99.0, 0.275, -0.129, 0.303, -0.996, 2.474, -3.627, 3.094, -1.412, 0.262),
    3: (-13.513, -0.007, 0.063, -0.905, 3.915, -11.14, 22.579, -42.015, 62.423, -43.822),
    4: (-1.546, -0.043, 0.333, -2.652, 9.223, -19.937, 27.635, -24.138, 12.124, -2.691),
    5: (1.843, -0.201, 0.644, -2.584, 6.676, -11.394, 12.72, -8.924, 3.567, -0.619),
    6: (-0.834, -0.234, 0.508, -1.175, 1.999, -2.39, 1.948, -1.025, 0.314, -0.042),
    7: (54.243, -0.038, 0.057, -0.007, -0.067, 0.106, -0.08, 0.034, -0.007, 0.001),
    8: (-1.043, 0.07, 0.116, -0.258, 0.229, -0.109, 0.029, -0.004, 0.0, 0.0),
    9: (62.653, 0.007, 0.221, -0.448, 0.398, -0.218, 0.079, -0.018, 0.002, 0.0),
    10: (85.631, 0.26, -0.264, 0.107, -0.01, -0.008, 0.004, -0.001, 0.0, 0.0),
    11: (-75.714, 0.199, -0.487, 0.422, -0.197, 0.056, -0.01, 0.001, 0.0, 0.0),
    12: (-1.059, -0.268, 0.078, -0.003, -0.006, 0.002, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.6645, 0.3625, 1.5459),  # 1
    (14.5459, 0.9343, None),
    (4.3848, 0.882, 1.5459),
    (-1.6066, 0.0307, None),
    (4.3362, 0.2351, 1.6795),  # 5
    (2.1666, 0.6, None),
    (-10.7495, 1.0885, 1.5459),
    (-1.1315, 0.0558, None),
    (-21.4222, 0.35, 1.6461),
    (40.1732, 0.2254, None),  # 10
    (12.5173, 0.35, 1.5712),
    (1.1334, 0.3005, None),
    (0.0, 0.11, 1.5183),
    (0.0, 0.625, None),  # 14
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
