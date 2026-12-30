"""Wide-angle lens, 7 elements, 2.21 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.24343, -0.19291, 0.1574, -0.080642, 0.015558, 0.0072247, -0.0045952, 0.0006482, 1.5672e-05),
    2: (0.0, 0.35552, 0.38357, -2.2132, 3.7457, 8.7418, -46.01, 78.545, -61.06, 17.802),
    4: (0.0, -0.10882, 0.49358, -6.1907, 35.22, -115.81, 184.61, -29.342, -289.56, 260.38),
    5: (0.0, 0.36017, -2.376, 6.5001, -10.159, 1.9279, 23.707, -44.126, 34.455, -10.621),
    6: (0.0, 0.49156, -2.4352, 7.19, -14.795, 19.985, -17.049, 8.8464, -2.5494, 0.313),
    7: (2.9607, 0.27106, -1.7711, 6.1911, -13.823, 19.406, -17.358, 9.7229, -3.1257, 0.44235),
    8: (0.0, 0.13342, -1.7919, 5.2936, -8.8168, 8.7053, -5.0666, 1.6504, -0.26045, 0.012722),
    9: (0.0, 0.023013, -0.86781, 2.2759, -3.234, 2.8496, -1.5896, 0.54534, -0.10508, 0.0087101),
    10: (0.0, 0.080853, -0.15859, 0.24051, -0.44691, 0.53775, -0.37174, 0.14705, -0.031101, 0.002729),
    11: (-5.2029, -0.080992, 0.23423, -0.33229, 0.24165, -0.13296, 0.058591, -0.026304, 0.0057066, -0.00051112),
    12: (0.0, 0.016363, -0.0022061, -0.068726, 0.025542, 0.015861, -0.01533, 0.0051325, -0.00080878, 5.0047e-05),
    13: (0.0, 0.015771, -0.06194, 0.0067249, 0.016362, -0.011278, 0.0034959, -0.00058117, 5.0278e-05, -1.7862e-06),
    14: (-5.6999, -0.13866, 0.028578, 0.012752, -0.011346, 0.0036794, -0.00051811, 5.429e-05, -2.1336e-06, 1.7998e-08),
    15: (-3.7923, -0.18326, 0.11542, -0.059169, 0.021288, -0.004924, 0.00071084, -6.1731e-05, 2.9411e-06, -5.8861e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-17.51013, 0.442, 1.5438),  # 1
    (2.68178, 0.679, None),
    (0.0, 0.052, None),
    (-66.86596, 0.58, 1.5438),
    (-1.80767, 0.033, None),  # 5
    (88.78659, 0.734, 1.5438),
    (-2.54039, 0.073, None),
    (4.28188, 0.26, 1.67),
    (2.20327, 0.418, None),
    (278.7655, 0.757, 1.5438),  # 10
    (-1.43659, 0.05, None),
    (9.1741, 0.38, 1.67),
    (2.70766, 0.142, None),
    (1.37133, 0.38, 1.661),
    (0.91155, 0.6, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.211, None),  # 17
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
