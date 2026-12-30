"""Miniature camera lens, 6 elements, 6.45 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0047212, -0.00080482, -0.0066648, 0.012648, -0.0084663, 0.0013901, 0.0010479, -0.00053617, 7.2953e-05),
    2: (0.0, 0.0024737, -0.022273, 0.01968, 0.012842, -0.035611, 0.02787, -0.01069, 0.002019, -0.00014842),
    3: (-0.1235, 0.0099697, -0.019809, 0.014793, 0.029977, -0.076564, 0.076174, -0.041892, 0.012593, -0.0016239),
    4: (-9.9558, -0.038795, 0.05693, -0.065493, 0.12463, -0.23876, 0.26107, -0.15559, 0.048196, -0.0061683),
    5: (22.6352, -0.033208, 0.051395, 0.031094, -0.13336, 0.13864, -0.067039, 0.015715, -0.0016777, 0.0),
    6: (3.4996, -0.0053102, 0.028562, -0.0063867, 0.029058, -0.081788, 0.054409, 0.070812, -0.10297, 0.034993),
    8: (-96.5757, -0.062708, -0.017318, 0.10102, -0.26409, 0.49711, -0.5905, 0.4342, -0.17504, 0.0291),
    9: (58.3209, -0.056125, -0.031456, 0.12018, -0.27987, 0.43603, -0.42043, 0.24564, -0.078471, 0.010426),
    10: (19.9, 0.016675, -0.058633, 0.079544, -0.10752, 0.090873, -0.049619, 0.016372, -0.0028798, 0.00020532),
    11: (0.0, 0.014492, -0.028145, 0.025315, -0.023283, 0.011665, -0.0036495, 0.00071326, -7.7265e-05, 3.4741e-06),
    12: (23.5909, -0.10338, 0.023818, -0.0034504, 0.0005172, -0.00070061, 0.00026377, -4.0412e-05, 2.8143e-06, -7.4276e-08),
    13: (-2.9317, -0.095773, 0.033241, -0.009641, 0.001934, -0.00026526, 2.2899e-05, -1.139e-06, 2.8857e-08, -2.7425e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8245, 0.3428, 1.55),  # 1
    (3.526, 0.12, None),
    (2.1262, 0.7975, 1.55),
    (13.4777, 0.0533, None),
    (8.123, 0.342, 1.67),  # 5
    (2.9789, 0.2262, None),
    (0.0, 0.292, None),
    (28.6145, 0.32, 1.55),
    (19.7433, 0.7916, None),
    (-7.9978, 0.4335, 1.67),  # 10
    (-4.2273, 0.5934, None),
    (10.6241, 0.6431, 1.55),
    (2.8468, 1.1308, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3137, None),  # 15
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
