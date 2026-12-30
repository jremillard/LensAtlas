"""Zoom lens, 9 elements, 29.028 to 82.132 mm, f/3.68 to 10.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (10.31, 8.51),
    2: (2.5, 60.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.5460015507, -1.580208730104e-06, -4.780586170732e-07, 1.425807030408e-08, -1.622302301838e-10),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (29.426, 2.3, 1.56732),  # 1
        (110.012, 0.8, None),
        (-35.891, 2.43, 1.8042),
        (12.004, 0.5, None),
        (18.13, 2.88, 1.64769),  # 5
        (-1494.739, 0.38, None),
        (25.296, 5.5, 1.497),
        (-7.232, 4.5, 1.834),
        (-13.676, 0.36, None),
        (237.843, 1.92, 1.5168),  # 10
        (-17.445, 1.0, None),
        (0.0, d12, None),
        (-49.256, 2.47, 1.72),
        (-15.453, 1.58, None),
        (-14.911, 1.4, 1.7725),  # 15
        (-99.496, 3.23, None),
        (-12.009, 1.3, 1.713),
        (-48.744, d18, None),  # 18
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
