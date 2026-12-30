"""Zoom lens, 15 elements, 28.8 to 193.998 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d28
    1: (1.5, 8.2407, 43.0788, 22.6609, 52.627666),
    2: (27.1463, 10.0787, 17.888, 8.8857, 80.203209),
    3: (48.4908, 10.6787, 7.2001, 3.7274, 94.443495),
    4: (56.9003, 11.2787, 1.75, 1.7, 97.460233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-5.2993, 5.73421e-07, -9.28161e-10, 1.88381e-12, -1.29468e-15),
    21: (7.7601, -4.85424e-06, -1.26065e-09, -2.95632e-13, -2.74874e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (115.8022, 1.5, 1.92286),  # 1
        (79.4173, 1.0, None),
        (79.0424, 10.73, 1.603),
        (-701.5145, 0.1, None),
        (76.7245, 4.33, 1.6516),  # 5
        (127.3222, d6, None),
        (182.6349, 1.2, 1.8042),
        (30.245, 8.06, None),
        (-219.8733, 0.9, 1.7725),
        (46.8071, 4.36, 1.84666),  # 10
        (0.0, d11, None),
        (-42.8771, 1.0, 1.6228),
        (54.7586, 6.03, 1.84666),
        (268.8082, d14, None),
        (0.0, 0.7, None),  # 15
        (94.9355, 3.94, 1.49782),
        (-208.769, 0.1, None),
        (50.5793, 9.22, 1.49782),
        (-55.678, 1.0, 1.834),
        (3712.9134, d20, None),  # 20
        (240.6326, 7.85, 1.7433),
        (-93.7463, 4.41, None),
        (118.8725, 9.58, 1.48749),
        (-42.3887, 0.1, None),
        (-158.9909, 7.0, 1.834),  # 25
        (46.9155, 4.3, None),
        (269.8997, 3.5, 1.8042),
        (-113.185, d28, None),  # 28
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
