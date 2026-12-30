"""Miniature camera lens, 7 elements, 4.804 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.055002, -0.00862, 0.019719, -0.04878, 0.061416, -0.04738, 0.021289, -0.00524, 0.000528),
    2: (-26.0973, -0.04292, 0.055554, -0.07536, 0.066566, -0.03618, 0.01155, -0.00207, 0.000165),
    3: (-36.1351, -0.04162, 0.048893, -0.07864, 0.079391, -0.04337, 0.014109, -0.00297, 0.000356),
    4: (-7.66553, -0.0165, 0.01116, -0.03292, 0.043974, -0.05263, 0.056504, -0.0304, 0.005911),
    5: (3.337325, -0.04652, 0.049134, -0.1038, 0.167627, -0.19024, 0.165026, -0.07793, 0.014471),
    6: (-0.02412, -0.05207, 0.019764, 0.012674, -0.00403, -0.04206, 0.094388, -0.06504, 0.015741),
    7: (-66.3047, -0.07065, -0.02908, 0.041965, -0.11679, 0.174957, -0.12258, 0.040671, -0.00488),
    8: (19.54898, -0.06049, 0.012663, -0.10426, 0.186276, -0.22707, 0.175833, -0.07314, 0.012434),
    9: (-5.93087, -0.02712, -0.00151, 0.063515, -0.12587, 0.092909, -0.02991, 0.003292, 0.0),
    10: (33.02479, -0.09413, 0.02661, 0.047806, -0.07202, 0.04396, -0.01237, 0.001304, 0.0),
    11: (-51.3785, 0.001924, -0.10804, 0.11432, -0.08252, 0.035053, -0.00798, 0.000753, 0.0),
    12: (-31.504, -0.00904, -0.00561, 0.001398, -0.00039, 9.31e-05, -1.2e-05, 5.9e-07, 0.0),
    13: (-0.47616, -0.19617, 0.090781, -0.02708, 0.005169, -0.00061, 4.35e-05, -1.7e-06, 2.73e-08),
    14: (-0.78006, -0.14942, 0.059181, -0.01981, 0.004571, -0.00067, 5.95e-05, -2.9e-06, 5.85e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.02988734, 0.807181, 1.546),  # 1
    (13.3648006, 0.03, None),
    (4.79376157, 0.225, 1.669),
    (2.78744479, 0.222343, None),
    (4.82360261, 0.289876, 1.546),  # 5
    (8.14950885, 0.32348, None),
    (7.95169453, 0.289634, 1.546),
    (13.2949054, 0.235983, None),
    (-5.3395632, 0.305164, 1.658),
    (-10.758919, 0.226057, None),  # 10
    (4.03734585, 0.85, 1.658),
    (4.00738375, 0.224389, None),
    (3.39858655, 0.782454, 1.537),
    (2.20528309, 0.13844, None),
    (0.0, 0.11, 1.519),  # 15
    (0.0, 0.690002, None),  # 16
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
