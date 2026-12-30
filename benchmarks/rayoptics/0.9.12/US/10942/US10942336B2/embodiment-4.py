"""Miniature camera lens, 7 elements, 4.18 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-12.3319, 0.22403, -0.32426, 0.37488, -0.27012, -0.072562, 0.35995, -0.35065, 0.15949, -0.028595),
    3: (-22.8678, -0.012862, -0.067056, 0.052296, -0.036578, -1.4162e-05, 0.067642, -0.08933, 0.049806, -0.010231),
    4: (-22.9473, -0.04629, -0.020539, -0.029814, 0.13029, -0.046665, -0.10115, 0.12816, -0.061725, 0.012065),
    5: (-15.3677, -0.035016, -0.024268, 0.06335, -0.2487, 0.73138, -1.1893, 1.0513, -0.4796, 0.089713),
    6: (69.8443, -0.051834, 0.086437, -0.33122, 0.77348, -1.1543, 1.0089, -0.46268, 0.092837, -0.0041415),
    7: (-24.1459, 0.085521, -0.10707, 0.1104, 0.052555, -0.56048, 1.1633, -1.2092, 0.66082, -0.14898),
    8: (99.0, -0.052359, 0.026074, -0.2456, 1.0545, -2.4919, 3.4684, -2.8711, 1.3108, -0.25284),
    9: (-99.0, -0.084903, -0.0058452, -0.0036737, 0.23356, -0.64251, 0.81359, -0.55072, 0.19603, -0.02983),
    10: (-0.024, -0.090836, 0.047373, -0.15268, 0.5419, -1.0251, 1.1093, -0.69054, 0.23288, -0.033977),
    11: (-2855.4865, -0.08598, 0.0069448, -0.029342, 0.14192, -0.20115, 0.14433, -0.054364, 0.0097612, -0.00059821),
    12: (-191.8028, 0.18254, -0.463, 0.64862, -0.73117, 0.59189, -0.32168, 0.10927, -0.020657, 0.0016464),
    13: (-19.4396, 0.047084, -0.043637, -0.015555, 0.031141, -0.018187, 0.0057615, -0.0010458, 0.00010191, -4.1395e-06),
    14: (-2.1175, -0.28681, 0.17977, -0.092497, 0.037442, -0.010521, 0.0019425, -0.00022552, 1.5024e-05, -4.4094e-07),
    15: (-4.6879, -0.12731, 0.065898, -0.02802, 0.0083989, -0.0017376, 0.00025656, -2.7005e-05, 1.8069e-06, -5.5515e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2934, None),  # 1
    (1.8304, 0.4322, 1.54),
    (3.9596, 0.185, None),
    (4.8265, 0.4201, 1.54),
    (-7.154, 0.03, None),  # 5
    (10.5134, 0.258, 1.66),
    (2.8193, 0.3186, None),
    (50.333, 0.25, 1.64),
    (30.2834, 0.0785, None),
    (1000.0, 0.4921, 1.64),  # 10
    (-18.5714, 0.2861, None),
    (5.8248, 0.5767, 1.64),
    (6.231, 0.1788, None),
    (2.0429, 0.5716, 1.54),
    (1.3443, 0.2726, None),  # 15
    (0.0, 0.3, 1.52),
    (0.0, 0.5497, None),
    (0.0, 0.011665, None),  # 18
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
