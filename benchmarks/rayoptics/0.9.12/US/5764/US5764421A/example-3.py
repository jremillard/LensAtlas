"""Zoom lens, 8 elements, 28.8 to 43.6 mm, f/4.12 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (15.5065, 8.1643, 13.03861),
    2: (10.7213, 4.3095, 21.75311),
    3: (4.5945, 1.574, 30.70571),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 4.2844e-05, 6.416e-07, 1.0302e-08),
    11: (0.0, 8.7603e-05, 5.7262e-07, 3.2542e-09),
    13: (0.0, 7.2383e-06, 4.8583e-08, -5.6908e-12),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (283.8916, 1.8, 1.51742),  # 1
        (20.0667, 5.863, None),
        (26.7692, 3.1, 1.84666),
        (39.4311, d4, None),
        (13.1273, 3.797, 1.58313),  # 5
        (-15942.0717, 0.984, None),
        (0.0, 1.5, None),
        (-12.9362, 1.469, 1.7555),
        (-171.2007, 1.129, None),
        (101.1493, 3.363, 1.691),  # 10
        (-16.9574, 0.5, None),
        (-37.5345, 1.493, 1.804),
        (-29.8849, d13, None),
        (-27.3929, 2.6, 1.84666),
        (-17.4501, 3.255, None),  # 15
        (-15.808, 1.48, 1.804),
        (-174.6693, d17, None),  # 17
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
