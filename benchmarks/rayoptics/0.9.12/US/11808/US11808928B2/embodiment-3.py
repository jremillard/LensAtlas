"""Zoom lens, 5 elements, 7.49 mm, f/2.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.2107, 0.0036889, -0.024652, 0.072007, -0.11752, 0.10817, -0.058867, 0.01872, -0.0032218, 0.00023221),
    3: (0.0, -0.43878, 0.59723, -0.61936, 0.68893, -0.66371, 0.42034, -0.15816, 0.03221, -0.0027434),
    4: (0.0, -0.37406, 0.64942, -0.82833, 1.0797, -1.05, 0.6222, -0.20706, 0.03407, -0.0019084),
    5: (0.0, -0.0083069, 0.31194, -0.85913, 1.8522, -2.4694, 2.0362, -1.0194, 0.285, -0.034311),
    6: (0.6719, -0.016012, -0.039464, 0.20154, -0.56718, 0.99508, -1.0857, 0.71339, -0.25889, 0.039771),
    7: (0.0, -0.080637, 0.010254, -0.22387, 0.58393, -0.86187, 0.8004, -0.45066, 0.13819, -0.017469),
    8: (57.2672, 0.15619, -0.35111, 0.9012, -2.6814, 5.3276, -6.6967, 5.2412, -2.3312, 0.45051),
    9: (-24.941, 0.22686, -0.059996, -0.28845, 1.0798, -2.2788, 3.16, -2.725, 1.3285, -0.27917),
    10: (-1.0, -0.12738, 0.51038, -1.0278, 1.3384, -1.1602, 0.62765, -0.19069, 0.024827, -4.0045e-05),
    11: (4.5056, -1.3879, 3.4227, -5.1157, 4.9742, -3.2175, 1.3722, -0.37112, 0.057771, -0.0039542),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7334, None),  # 1
    (1.8082, 0.9274, 1.55),
    (2.6429, 0.0305, None),
    (2.7027, 0.23, 1.67),
    (2.6648, 0.8574, None),  # 5
    (2.5058, 0.634, 1.51),
    (5.7061, 0.3893, None),
    (-8.5665, 0.2346, 1.55),
    (15.2986, 1.736, None),
    (-1.1383, 0.7212, 1.62),  # 10
    (-5.6857, 0.0451, None),
    (0.0, 0.25, 1.52),
    (0.0, 0.0446, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
