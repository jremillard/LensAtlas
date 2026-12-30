"""Miniature camera lens, 6 elements, 2.72 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.23119, -0.087181, -0.073833, 20.763, -244.71, 1408.5, -4429.8, 7337.8, -5033.6),
    3: (0.0, -0.40015, 0.27647, 10.408, -124.05, 852.38, -3591.2, 9094.7, -12628.0, 7367.2),
    4: (0.0, -0.27732, 0.70068, -1.2239, 7.3139, -48.862, 172.24, -312.06, 281.66, -97.673),
    5: (0.0, 0.50994, -5.9587, 40.48, -195.61, 663.75, -1566.1, 2495.8, -2533.2, 1456.3),
    6: (0.0, 0.06909, -4.063, 25.996, -119.31, 405.23, -1013.4, 1833.0, -2327.3, 1990.1),
    7: (0.0, -0.35952, 0.34893, -1.7417, 8.308, -25.343, 51.952, -75.166, 78.401, -58.356),
    8: (0.0, 0.1142, -3.1608, 23.266, -98.963, 281.12, -560.43, 805.37, -841.53, 632.62),
    9: (0.0, 0.8272, -7.0587, 31.945, -111.57, 344.91, -917.99, 1931.0, -3041.5, 3495.8),
    10: (0.0, 2.1385, -12.245, 56.387, -232.54, 794.27, -2042.9, 3827.2, -5197.6, 5104.9),
    11: (-0.0051, -0.45694, 0.95683, -0.072141, -11.424, 46.951, -98.131, 127.05, -107.49, 58.492),
    12: (-1.0, -1.2635, 3.0615, -8.228, 16.538, -22.878, 22.084, -15.219, 7.5978, -2.7567),
    13: (-1.0, -0.54987, 0.38108, -0.28248, 0.31687, -0.33429, 0.24349, -0.12007, 0.041081, -0.009908),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0318, None),  # 1
    (-27.8006, 0.235, 1.62),
    (-5.8486, 0.03, None),
    (34.8228, 0.4945, 1.55),
    (-1.3161, 0.03, None),  # 5
    (3.5581, 0.2313, 1.67),
    (1.329, 0.308, None),
    (-5.8249, 0.3292, 1.62),
    (-10.8068, 0.1651, None),
    (-1.3726, 0.54, 1.55),  # 10
    (-1.8036, 0.0498, None),
    (0.7521, 0.6564, 1.54),
    (0.7821, 0.5311, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5576, None),  # 15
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
