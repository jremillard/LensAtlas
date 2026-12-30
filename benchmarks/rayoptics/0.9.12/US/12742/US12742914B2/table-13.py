"""Miniature camera lens, 5 elements, 3.607 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.44955, -0.066593, -0.43861, 52.571, -1205.7, 15000.0, -119390.0, 648710.0, -2480400.0, 6748000.0, -12999000.0, 17335000.0, -15223000.0, 7919900.0, -1849200.0),
    2: (-31.007, -0.25123, -0.48023, 9.4595, -4.1833, -869.41, 9304.7, -51180.0, 174060.0, -380950.0, 524730.0, -407250.0, 103690.0, 71847.0, -43990.0),
    3: (-99.0, -0.23753, 2.9966, -74.907, 1250.4, -13184.0, 92722.0, -451810.0, 1558200.0, -3832000.0, 6679100.0, -8062200.0, 6410500.0, -3020700.0, 639090.0),
    4: (8.953, -0.063115, 2.0688, -28.283, 249.96, -1487.3, 6193.9, -18501.0, 40145.0, -63400.0, 72192.0, -57796.0, 30894.0, -9894.7, 1432.2),
    9: (99.0, 0.034175, -0.41885, 2.502, -13.731, 56.006, -154.68, 288.1, -365.45, 314.61, -178.44, 61.386, -9.8469, -0.359, 0.25647),
    10: (-52.072, 0.232, 0.34161, -5.7029, 21.391, -48.098, 76.326, -90.972, 83.089, -57.844, 30.001, -11.154, 2.7936, -0.42042, 0.02864),
    11: (59.962, 0.30403, 0.34949, -3.6233, 10.068, -17.472, 21.524, -19.545, 13.174, -6.5413, 2.3489, -0.59074, 0.098386, -0.0097261, 0.00043148),
    12: (-7.1919, -0.30742, 1.7875, -4.345, 6.3131, -6.2083, 4.3509, -2.23, 0.84551, -0.23713, 0.048607, -0.007081, 0.00069439, -4.1086e-05, 1.1077e-06),
    13: (-2.5706, -0.73736, 1.3525, -1.7996, 1.6389, -1.0444, 0.46397, -0.14002, 0.026866, -0.0025482, -0.00012597, 7.2625e-05, -9.6969e-06, 6.1976e-07, -1.6214e-08),
    14: (-0.96123, -0.84241, 1.1634, -1.3293, 1.1176, -0.68547, 0.30879, -0.10309, 0.025609, -0.0047127, 0.00063296, -6.0221e-05, 3.8413e-06, -1.4723e-07, 2.5619e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7526, 0.8, 1.543),  # 1
    (-46.3907, 0.0238, None),
    (11.6472, 0.23, 1.657),
    (3.7555, 0.2227, None),
    (0.0, 0.1, 1.516),  # 5
    (0.0, 0.28, 1.548),
    (0.0, 0.02, 1.529),
    (0.0, 0.2, None),
    (57.3964, 0.3884, 1.534),
    (-9.247, 0.1422, None),  # 10
    (14.178, 0.45, 1.647),
    (4.3684, 0.2809, None),
    (1.0053, 0.537, 1.534),
    (0.8126, 0.5103, None),
    (0.0, 0.21, None),  # 15
    (0.0, 0.2047, None),  # 16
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
