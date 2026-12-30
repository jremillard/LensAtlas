"""Zoom lens, 7 elements, 28 to 70 mm, f/4.3 to 10.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (9.6388, 8.1479),
    2: (2.1909, 47.4168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.19797604, -3.180115265419e-05, 4.918745693776e-07, -5.888868149705e-09, 3.780920882816e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.48069, 1.45, 1.71714),  # 1
        (17.59279, 1.0651, None),
        (-15.9342, 2.6327, 1.835),
        (8.18269, 0.0721, None),
        (8.34719, 3.2, 1.497),  # 5
        (-13.71535, 1.9, None),
        (24.48134, 3.2, 1.56707),
        (-13.04924, 0.8, None),
        (0.0, d9, None),
        (-51.17139, 2.75, 1.71778),  # 10
        (-13.89045, 1.4899, None),
        (-12.86978, 0.8, 1.85),
        (-31.05753, 1.9636, None),
        (-12.13531, 0.8, 1.835),
        (-86.92491, d15, None),  # 15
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
