"""Miniature camera lens, 6 elements, 4.76 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.8545408, -0.0009733587, -0.01745493, 0.05751364, -0.129247, 0.157765, -0.1164003, 0.05053526, -0.01177586, 0.001131975),
    3: (-19.68625, 0.06835843, -0.1739687, 0.08239434, 0.05540121, -0.09353644, 0.05609571, -0.01769711, 0.002767305, -0.0001536944),
    4: (-11.44706, 0.05747825, -0.09054763, -0.03813965, 0.08752429, 0.05871093, -0.1536973, 0.1062134, -0.0334733, 0.004109167),
    5: (0.0, -0.129133, 0.04214031, 0.05630412, 0.2749081, -0.809993, 0.8461634, -0.4405203, 0.1153043, -0.01211923),
    6: (0.0, -0.1190912, 0.2260608, -0.2952742, 0.7520757, -1.347761, 1.279628, -0.6573125, 0.1751156, -0.01903887),
    7: (2.273931, -0.0210642, 0.1688709, -0.1729928, 0.02628245, 0.2049459, -0.3824796, 0.3510008, -0.1644881, 0.03163673),
    8: (-4.691611, -0.08514209, -0.01510136, 0.09607961, -0.1818491, 0.1715618, -0.08684838, 0.01810031, 0.0, 0.0),
    9: (-0.2374155, -0.07793831, 0.01418414, -0.03429294, 0.03643009, -0.02308148, 0.006318187, -0.0002660419, 0.0, 0.0),
    10: (-0.4037067, 0.008957518, 0.02038801, -0.07075564, 0.0597134, -0.02764974, 0.005995413, -0.0003952858, 0.0, 0.0),
    11: (-5.724413, 0.10206, -0.2280711, 0.2142919, -0.1198699, 0.04046513, -0.007553717, 0.0005922711, 0.0, 0.0),
    12: (0.0, 0.1832165, -0.3229402, 0.2226415, -0.09232555, 0.02263471, -0.002979894, 0.0001632166, 0.0, 0.0),
    13: (0.0, 0.1227451, -0.1920293, 0.1107136, -0.03652889, 0.006968088, -0.0007026578, 2.884144e-05, 0.0, 0.0),
    14: (5.051585, -0.2239277, 0.1000785, -0.02402395, 0.003519721, -0.0003144935, 1.579445e-05, -3.432192e-07, 0.0, 0.0),
    15: (-8.871487, -0.112004, 0.05330926, -0.01553288, 0.002776633, -0.0002990374, 1.75829e-05, -4.276717e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4107, None),  # 1
    (1.9957, 0.575, 1.544),
    (2.4, 0.0933, None),
    (2.1235, 0.6071, 1.544),
    (7.9, 0.03, None),  # 5
    (27.9556, 0.25, 1.671),
    (5.7272, 0.3797, None),
    (5.583, 0.326, 1.671),
    (6.5403, 0.4791, None),
    (-7.7668, 0.4962, 1.535),  # 10
    (-2.4301, 0.1246, None),
    (0.0, 0.4, 1.661),
    (0.0, 0.2318, None),
    (8.1692, 0.48, 1.535),
    (1.6738, 0.4, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.5253, None),  # 17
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
