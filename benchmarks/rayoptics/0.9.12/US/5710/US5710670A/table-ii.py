"""Zoom lens, 2 elements, 26 to 45 mm, f/10.2 to 13.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (10.62, 30.49),
    2: (6.58, 34.78),
    3: (2.53, 42.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.40389, -4.8894e-05, -9.6192e-08, 0.0, 0.0),
    2: (-0.22785, 0.00010231, -1.2487e-06, -7.0536e-09, 0.0),
    3: (1.28056, -0.00093197, -0.00018598, 6.1481e-06, -4.6908e-06),
    4: (6.74359, 0.0024192, -0.0025293, 0.0013952, -0.00024267),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 4: radius (0 is flat), thickness, index."""
    return [
        (37.406, 1.5, 1.49116),  # 1
        (10.025, d2, None),
        (4.207, 2.27, 1.49116),
        (6.759, d4, None),  # 4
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
