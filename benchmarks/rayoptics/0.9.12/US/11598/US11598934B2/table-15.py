"""Miniature camera lens, 7 elements, 6.83 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.041, 0.000725, 0.002039, -0.00393, 0.005152, -0.0041, 0.002014, -0.0006, 9.95e-05, -7.1e-06),
    2: (2.6205, -0.0072, 0.018708, -0.01927, 0.010793, -0.00237, -0.0007, 0.00059, -0.00014, 1.22e-05),
    3: (-1.0, -0.02103, 0.023125, -0.02397, 0.016555, -0.00717, 0.001913, -0.00028, 1.51e-05, 2.31e-07),
    4: (0.4308, -0.01728, 0.015818, -0.02109, 0.019719, -0.01165, 0.004384, -0.001, 0.000124, -6.3e-06),
    5: (-0.5166, 0.008683, 0.002511, 0.001925, -0.00479, 0.00544, -0.00346, 0.00132, -0.00028, 2.57e-05),
    6: (35.7508, 0.000867, 0.002019, 0.00207, -0.00925, 0.014822, -0.01246, 0.005923, -0.0015, 0.000159),
    7: (19.6926, -0.03087, 0.022282, -0.05596, 0.080379, -0.07701, 0.047435, -0.0181, 0.003878, -0.00036),
    8: (-99.0, -0.038, 0.025913, -0.03454, 0.031348, -0.01991, 0.008377, -0.00221, 0.000331, -2.1e-05),
    9: (-1.61, -0.05143, 0.022482, -0.00952, 0.002808, -0.00067, 0.000129, -2.1e-05, 2.31e-06, -1.2e-07),
    10: (-19.1365, -0.04423, 0.017417, -0.00563, 0.001285, -0.0002, 1.98e-05, -8.6e-07, -1.1e-08, 1.57e-09),
    11: (-16.6333, -0.00457, -0.0007, 0.000352, -0.00013, 2.12e-05, -1.7e-06, 7.63e-08, -1.7e-09, 1.36e-11),
    12: (-5.969, 0.004618, -0.0013, 0.000427, -0.00012, 1.79e-05, -1.5e-06, 6.96e-08, -1.7e-09, 1.82e-11),
    13: (-2.5469, 0.002818, -0.00258, 0.000832, -0.00012, 9.12e-06, -4.4e-07, 1.26e-08, -2e-10, 1.4e-12),
    14: (80.2021, 0.005226, -0.00204, 0.000328, -3.2e-05, 1.99e-06, -7.9e-08, 1.97e-09, -2.8e-11, 1.66e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.4964, 0.8377, 1.55),  # 1
    (6.4142, 0.0454, None),
    (4.4346, 0.31, 1.67),
    (2.9005, 0.2035, None),
    (4.9663, 0.4701, 1.55),  # 5
    (12.0805, 0.6068, None),
    (-19.9008, 0.4318, 1.67),
    (-113.617, 0.4387, None),
    (6.8415, 0.47, 1.65),
    (6.7723, 0.7559, None),  # 10
    (5.6498, 1.043, 1.55),
    (-8.8379, 0.8073, None),
    (-2.1719, 0.64, 1.54),
    (-100.0, 0.2113, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4187, None),  # 16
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
