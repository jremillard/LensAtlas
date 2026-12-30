"""Miniature camera lens, 6 elements, 3.79 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.0401, -0.018366, -0.041218, 0.082916, -0.15856, 0.1078, -0.024996, 0.0),
    3: (-8.027, -0.13925, -0.061657, 0.066996, 0.15204, -0.15395, 0.034867, 0.0),
    4: (-11.237, -0.13286, -0.08229, 0.20653, 0.071115, -0.14642, 0.036653, 0.0),
    5: (-30.0, 0.016257, -0.32143, 0.70755, -0.8055, 0.48244, -0.11889, 0.0),
    6: (-21.75, 0.033754, -0.21823, 0.2813, -0.25569, 0.15672, -0.039538, 0.0),
    7: (1.527, -0.07784, 0.1305, -0.35414, 0.43857, -0.25883, 0.062218, 0.0),
    8: (-12.631, -0.11216, 0.054239, 0.0023514, -0.079048, 0.059349, -0.014913, 0.0),
    9: (-19.224, -0.057216, -0.056625, 0.10206, -0.092487, 0.038074, -0.005636, 0.00028586),
    10: (-6.3092, -0.030278, -0.023476, -0.05454, 0.10642, -0.068881, 0.019396, -0.0019341),
    11: (-5.384, -0.052444, 0.013855, -0.070565, 0.098631, -0.051532, 0.011855, -0.0010028),
    12: (3.0, 0.018158, -0.2663, 0.30525, -0.16395, 0.047247, -0.0070031, 0.00042034),
    13: (-5.7432, -0.089203, 0.034362, -0.0071731, 0.00051871, 4.4563e-05, -9.6562e-06, 4.7213e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.172, None),  # 1
    (1.972, 0.412, 1.544),
    (3.063, 0.074, None),
    (4.097, 0.53, 1.544),
    (-4.68, 0.04, None),  # 5
    (65.939, 0.235, 1.65),
    (3.229, 0.403, None),
    (2.661, 0.323, 1.65),
    (2.449, 0.345, None),
    (23.186, 0.876, 1.535),  # 10
    (-1.084, 0.167, None),
    (-5.548, 0.495, 1.535),
    (1.125, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.24, None),  # 15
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
