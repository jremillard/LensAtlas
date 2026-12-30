"""Miniature camera lens, 7 elements, 3.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-15.1783, 0.2163, -0.40114, 0.5697, -0.63928, 0.45938, -0.20048, 0.051727, -0.0072827, 0.00043241),
    3: (-18.0116, 0.076932, -0.34383, 0.38004, -0.33919, 0.3253, -0.2186, 0.083348, -0.016364, 0.0012921),
    4: (-15.8378, 0.033739, -0.17623, 0.12337, -0.2114, 0.5986, -0.67654, 0.35944, -0.092069, 0.0092153),
    5: (86.0091, -0.019194, -0.073838, -0.041754, 0.33266, -0.45982, 0.30309, -0.10633, 0.019139, -0.0013935),
    6: (43.8529, -0.025479, 0.024295, -0.40605, 1.109, -1.481, 1.0683, -0.39294, 0.057956, -0.00019945),
    7: (-16.1558, 0.074823, -0.080041, 0.1547, -0.38045, 0.64804, -0.66922, 0.40389, -0.12765, 0.016156),
    8: (-98.6008, -0.072068, 0.13875, -0.36346, 0.6531, -0.71856, 0.48241, -0.19212, 0.041472, -0.0037258),
    9: (0.6953, -0.13912, 0.25264, -0.6352, 0.92615, -0.82716, 0.46556, -0.15976, 0.030522, -0.0024938),
    10: (-29.6768, -0.060532, 0.36199, -0.75494, 0.86188, -0.66208, 0.33851, -0.10877, 0.019722, -0.0015303),
    11: (99.0, -0.023134, 0.10232, -0.099439, 0.0061403, 0.027112, -0.014129, 0.003162, -0.00034164, 1.4582e-05),
    12: (-46.8778, 0.19664, -0.37758, 0.3495, -0.23163, 0.092298, -0.019177, 0.0015097, 7.3566e-05, -1.3294e-05),
    13: (-96.6227, 0.15571, -0.21286, 0.1283, -0.054956, 0.01658, -0.0032181, 0.00037354, -2.3415e-05, 6.0692e-07),
    14: (-6.9459, -0.22139, 0.086294, -0.014592, 9.1141e-05, 0.00049848, -0.00010873, 1.1212e-05, -5.8396e-07, 1.2288e-08),
    15: (-4.0677, -0.15803, 0.081806, -0.031038, 0.0086596, -0.0016783, 0.00021093, -1.6106e-05, 6.7346e-07, -1.1771e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2288, None),  # 1
    (1.8979, 0.3632, 1.55),
    (2.1154, 0.1027, None),
    (2.3638, 0.548, 1.55),
    (-13.2836, 0.0789, None),  # 5
    (9.5341, 0.26, 1.67),
    (3.0428, 0.3236, None),
    (9.0934, 0.3579, 1.65),
    (8.2409, 0.244, None),
    (6.5895, 0.361, 1.55),  # 10
    (-83.7655, 0.1806, None),
    (5.4745, 0.4029, 1.65),
    (3.5038, 0.1, None),
    (1.1721, 0.5144, 1.55),
    (1.0047, 0.2786, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.6541, None),  # 17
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
