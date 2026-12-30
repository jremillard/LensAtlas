"""Zoom lens, 13 elements, 4.62 to 124.8 mm, f/1.68 to 4.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.65, 25.62, 7.84, 9.86),
    2: (25.58, 0.69, 16.78, 0.92),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    13: (0.259048, -0.0054323387, 0.018458669, -0.083800156, 0.22884078, -0.40828552, 0.50957713, -0.46399401, 0.31667363, -0.1648069, 0.066048569, -0.020454941, 0.0048821794, -0.00088938937, 0.00012134201, -1.1997289e-05, 8.1144363e-07, -3.3572686e-08, 6.40642e-10),
    14: (0.1819002, -0.0038851571, 0.00048333654, 2.5146645e-05, -7.7664992e-06, -2.0432233e-06, -3.4832048e-07, -2.5233303e-08, 2.4372757e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (-0.0094814, 9.6051366e-05, -4.283424e-06, -9.4976029e-07, -1.1597977e-07, 4.4991318e-10, -5.2274392e-09, 1.2621872e-09, 3.1245105e-11, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (0.014151, 0.00019329569, 0.00011140144, -2.0471403e-06, -2.0311164e-06, 6.4457224e-07, -3.5422669e-08, -3.4856769e-09, 3.8598034e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (55.2167, 1.3, 1.84666),  # 1
        (31.464, 5.51, 1.497),
        (142.5803, 0.1, None),
        (42.8762, 3.8, 1.497),
        (313.8776, 0.1, None),  # 5
        (28.4401, 3.55, 1.72916),
        (74.8798, d7, None),
        (84.141, 0.6, 1.883),
        (5.8698, 2.8, None),
        (-82.1272, 0.61, 1.90366),  # 10
        (8.15, 3.05, 1.92286),
        (0.0, 0.1, None),
        (31.6059, 1.1, 1.53389),
        (30.7974, d14, None),
        (0.0, 1.4, None),  # 15
        (9.1821, 3.0, 1.80348),
        (29.9807, 0.7, None),
        (10.2594, 0.6, 1.94595),
        (6.9, d19, None),
        (18.5895, 2.4, 1.48749),  # 20
        (-18.5895, 0.68, None),
        (-9.925, 0.55, 1.92286),
        (-14.9, 0.1, None),
        (0.0, 1.8, 1.62299),
        (-14.9014, d25, None),  # 25
        (0.0, 1.7, 1.5168),
        (0.0, 2.35, None),  # 27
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
