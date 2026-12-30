"""Zoom lens, 11 elements, 18.52 to 53 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19
    1: (26.71, 3.7, 15.77, 37.537077),
    2: (2.5, 17.27, 2.2, 61.703892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.7053e-05, -5.7717e-08, 7.7623e-11, -6.2272e-13),
}  # fmt: skip


def rows(d6, d11, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (67.301, 1.3, 1.62299),  # 1
        (16.981, 8.08, None),
        (113.962, 1.2, 1.60793),
        (19.814, 1.98, None),
        (31.47, 3.26, 1.80524),  # 5
        (75.522, d6, None),
        (117.936, 2.51, 1.52682),
        (-38.752, 0.1, None),
        (20.698, 3.9, 1.48749),
        (-36.164, 1.0, 1.84666),  # 10
        (-153.476, d11, None),
        (-46.578, 2.06, 1.80518),
        (-16.588, 1.0, 1.73147),
        (43.771, d14, None),
        (132.973, 2.93, 1.603),  # 15
        (-27.789, 0.1, None),
        (-349.749, 4.16, 1.53664),
        (-14.513, 1.0, 1.80518),
        (-35.67, d19, None),  # 19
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
