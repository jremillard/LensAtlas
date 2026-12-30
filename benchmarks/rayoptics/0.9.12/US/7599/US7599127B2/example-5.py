"""Zoom lens, 5 elements, 5.95 to 17 mm, f/2.9 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (11.22762, 8.72004, 0.545216),
    2: (4.66186, 12.19693, 0.54534),
    3: (0.68998, 18.20636, 0.545676),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1842, -0.00065492, -4.9988e-05, 1.7479e-06, -1.3986e-07),
    5: (-0.6169, 0.00018811, 2.9052e-05, 0.0, 0.0),
    6: (0.0, 0.0026076, -7.4667e-05, 9.4235e-07, 0.0),
    11: (2.382, -0.00016692, 7.1725e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (169.5207, 1.0, 1.8061),  # 1
        (4.3036, 1.6, None),
        (7.9259, 1.6, 1.80809),
        (24.6773, d4, None),
        (4.067, 2.0, 1.6935),  # 5
        (-15.8434, -0.1, None),
        (0.0, 0.2, None),
        (24.7895, 0.8, 2.0033),
        (3.8309, 0.7, None),
        (-68.6946, 1.2, 1.58332),  # 10
        (-6.1314, d11, None),
        (0.0, 0.76, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, d15, None),  # 15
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
