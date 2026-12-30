"""Miniature camera lens, 6 elements, 3.365 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-13.9, 0.509, -1.36, 2.65, -2.6, -0.652, 5.65, -8.61, 7.13, -2.69),
    2: (-5.68, -0.242, 0.0891, 0.0968, 0.592, -1.48, -0.618, 0.733, 0.609, -0.111),
    3: (-80.4, -0.279, 0.25, 0.824, -1.32, -4.04, 19.8, -37.3, 32.8, -11.5),
    4: (-340.0, -0.241, 0.0994, 1.67, -4.02, -5.91, 53.4, -116.0, 112.0, -41.8),
    5: (-400.0, -0.515, 0.0332, 2.71, -11.9, 24.2, -14.2, -32.3, 59.9, -28.8),
    6: (6.23, -0.123, -0.215, 0.529, -0.872, 0.495, 0.309, -0.504, 0.16, 0.0145),
    7: (-297.0, 0.0526, -0.0374, 0.0164, 0.0167, -0.0211, -0.0232, 0.00978, 0.0118, -0.00509),
    8: (-16.2, -0.307, 0.64, -0.952, 1.0, -0.508, -0.00877, 0.122, -0.0485, 0.00622),
    9: (178.0, -0.0343, -0.00678, 0.000727, 0.000148, 4.19e-05, 4.25e-05, 1.32e-05, 9.38e-07, -1.76e-06),
    10: (-102.0, -0.108, 0.0465, -0.0115, -0.000542, 0.000392, 5.23e-05, -1.08e-05, -1.48e-06, 4.99e-07),
    11: (-233.0, -0.339, 0.207, -0.063, 0.00978, -0.000203, -0.00022, 4.32e-05, -3.56e-06, 1.03e-07),
    12: (-30.5, -0.114, 0.0517, -0.0132, 0.00205, -6.28e-05, -3.58e-05, 3.89e-06, 1.8e-07, -2.97e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.79, 0.589, 1.5444),  # 1
    (1.923, 0.055, None),
    (3.04, 0.21, 1.5444),
    (15.117, 0.255, None),
    (15.343, 0.413, 1.661),  # 5
    (3.612, 0.141, None),
    (-6.478, 0.404, 1.7504),
    (-1.829, 0.514, None),
    (25.666, 0.713, 1.5444),
    (-11.498, 0.258, None),  # 10
    (4.058, 0.367, 1.5346),
    (1.786, 0.54, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.27, None),  # 14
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
