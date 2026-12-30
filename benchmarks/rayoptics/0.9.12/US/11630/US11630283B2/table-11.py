"""Miniature camera lens, 6 elements, 6.36 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0075, -0.0021366, -0.0072298, 0.016089, -0.026799, 0.025811, -0.015433, 0.0055216, -0.0010938, 9.2642e-05),
    2: (0.0, 0.035204, -0.040216, 0.042878, -0.037886, 0.026152, -0.012889, 0.0040735, -0.0007206, 5.3609e-05),
    3: (0.307, 0.0094762, -0.025574, 0.061706, -0.073564, 0.064522, -0.038319, 0.014116, -0.0029314, 0.00026058),
    4: (0.3372, -0.022528, 0.039169, -0.066428, 0.19075, -0.30145, 0.28523, -0.15712, 0.04564, -0.0054197),
    5: (-0.8135, -0.01382, 0.011974, 0.0704, -0.17371, 0.2781, -0.27245, 0.16567, -0.057782, 0.0090397),
    6: (2.8542, -0.074634, 0.10859, -0.37977, 1.0333, -1.8335, 2.0644, -1.4215, 0.54671, -0.090103),
    7: (7.7786, -0.22377, -0.02995, 0.36382, -1.3117, 2.4369, -2.6888, 1.7225, -0.58324, 0.080624),
    8: (-6.5126, -0.1934, 0.12681, -0.017067, 0.20172, -0.16343, 0.091782, -0.037343, 0.012746, -0.0023169),
    9: (-38.8065, -0.27868, -0.019666, 0.84374, -3.296, 6.8882, -8.6864, 6.5494, -2.3275, -0.53463),
    10: (-1.2399, -0.36784, 0.46713, -0.54904, 0.31669, 0.16071, -0.49752, 0.49097, -0.29189, 0.11609),
    11: (100.0, -0.088826, 0.12156, 0.049871, -0.32788, 0.45222, -0.36121, 0.19386, -0.073401, 0.019897),
    12: (29.0594, -0.17522, 0.20105, -0.24052, 0.27951, -0.25333, 0.16365, -0.07474, 0.024312, -0.0056457),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8837, 0.9608, 1.55),  # 1
    (-32.048, 0.1, None),
    (7.8856, 0.2262, 1.68),
    (2.8972, 0.6092, None),
    (4.2336, 0.385, 1.54),  # 5
    (4.7684, 0.4256, None),
    (5.2397, 0.22, 1.67),
    (3.7039, 0.6606, None),
    (4.2036, 0.3439, 1.54),
    (1.6758, 0.3565, None),  # 10
    (-25.1839, 0.9381, 1.68),
    (-17.3893, 0.1687, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2728, None),  # 14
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
