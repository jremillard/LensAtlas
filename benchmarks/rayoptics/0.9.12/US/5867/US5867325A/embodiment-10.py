"""Wide-angle zoom lens for a compact camera, 9 elements, 28.24 to 79.1423 mm, f/3.6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d18
    1: (17.4357, 5.8276, 14.8683),
    2: (8.573, 3.5838, 27.5533),
    3: (1.2558, 2.2306, 52.2012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.4851e-05, -4.133e-08, -8.8335e-11, -2.2768e-13),
    8: (0.0, -1.3973e-05, -4.6851e-08, 5.3572e-10, -5.2898e-12),
}  # fmt: skip


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-62.5972, 1.3814, 1.84042),  # 1
        (17.5587, 3.1782, None),
        (25.4141, 3.7674, 1.7552),
        (278.1139, d4, None),
        (17.2463, 4.7343, 1.48749),  # 5
        (-165.0839, 1.507, None),
        (0.0, 1.8839, None),
        (18.2126, 5.6512, 1.56384),
        (-15.9258, 1.2558, 1.86074),
        (-84.1314, 0.8054, None),  # 10
        (0.0, 2.097, None),
        (50.1432, 1.507, 1.69895),
        (-32.2233, 1.0047, 1.77279),
        (20.5654, d14, None),
        (-191.0295, 3.1395, 1.6727),  # 15
        (-20.9698, 2.8256, None),
        (-10.1338, 1.2558, 1.7481),
        (-25.1297, d18, None),  # 18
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
