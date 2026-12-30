"""Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.65 to 7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d17
    1: (3.5, 7.772, 7.0),
    2: (6.683, 4.588, 16.546),
    3: (9.164, 2.108, 29.388),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.1972e-05, -2.5313e-08, 4.2076e-09, -4.3544e-11),
}  # fmt: skip


def rows(d3, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (12.891, 1.6338, 1.80518),  # 1
        (9.968, 3.3742, 1.48749),
        (20.7379, d3, None),
        (0.0, 1.8, None),
        (-10.9532, 1.0, 1.58913),  # 5
        (-32.2733, 1.9483, None),
        (301.7936, 2.3, 1.6398),
        (-18.2529, 0.5079, None),
        (31.8888, 1.0004, 1.80518),
        (15.0727, 4.2059, 1.60729),  # 10
        (-28.873, d11, None),
        (-15.9181, 2.326, 1.6398),
        (-13.0578, 0.2, None),
        (-26.6001, 1.4, 1.7725),
        (-284.8814, 4.3, None),  # 15
        (-14.7071, 1.7, 1.72916),
        (-42.5091, d17, None),  # 17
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
