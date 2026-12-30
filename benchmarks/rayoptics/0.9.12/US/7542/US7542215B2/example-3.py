"""Zoom lens, 5 elements, 5.9 to 9.5 mm, f/2.97 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (13.88667, 6.71122, 2.219856),
    2: (5.98922, 9.27241, 2.21998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7285, 0.0003019, -1.8369e-07, 1.7019e-07, -2.1149e-09),
    6: (-100.0, 0.001529, 3.7843e-06, -3.1287e-06, -8.7885e-08),
    10: (-1.8775, -0.00052515, -8.7225e-06, 1.1598e-05, 8.707e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (42.3978, 1.0, 1.85135),  # 1
        (5.0211, 1.5741, None),
        (7.7993, 1.6, 1.84666),
        (17.1249, d4, None),
        (4.8678, 1.8, 1.6935),  # 5
        (295.5644, 0.1129, None),
        (35.0414, 1.7251, 1.84666),
        (5.3343, 0.5199, None),
        (-157.7674, 1.0, 1.6935),
        (-7.547, d10, None),  # 10
        (0.0, 0.6, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.5168),
        (0.0, d14, None),  # 14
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
print(json.dumps(out))
