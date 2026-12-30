"""Zoom lens, 18 elements, 18.5 to 195 mm, f/3.57 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d24, d31
    1: (2.07, 29.4, 10.1, 38.044729),
    2: (38.0, 11.0, 4.6, 67.300536),
    3: (60.0, 1.8, 3.0, 79.172082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.0079e-05, -4.1758e-08, 1.3686e-10, -2.1874e-13),
    21: (0.0, 9.6662e-06, 3.2925e-09, 0.0, 0.0),
    25: (0.0, -1.9472e-05, 2.7502e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (134.2298, 2.0, 1.85026),  # 1
        (64.093, 8.8, 1.497),
        (-455.1922, 0.1, None),
        (59.0442, 6.3, 1.603),
        (278.8837, d5, None),  # 5
        (169.6714, 0.15, 1.55389),
        (116.5468, 1.2, 1.816),
        (14.1945, 5.6, None),
        (-50.0283, 1.0, 1.816),
        (39.1951, 0.1, None),  # 10
        (27.2138, 4.8, 1.84666),
        (-47.239, 0.9, None),
        (-26.4293, 1.0, 1.788),
        (-144.6464, d14, None),
        (0.0, 0.5, None),  # 15
        (40.5909, 3.0, 1.603),
        (-40.5909, 0.1, None),
        (26.4211, 3.6, 1.497),
        (-31.357, 1.0, 1.85026),
        (0.0, 3.0, None),  # 20
        (-48.0486, 0.1, 1.55389),
        (-50.9404, 1.0, 1.7725),
        (29.81, 1.8, 1.80518),
        (78.3305, d24, None),
        (80.0866, 4.4, 1.676974),  # 25
        (-32.2199, 0.6, None),
        (119.1591, 4.0, 1.48749),
        (-32.095, 1.4, 1.834),
        (60.5341, 1.5, None),
        (-119.5799, 3.3, 1.5168),  # 30
        (-28.0454, d31, None),  # 31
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
