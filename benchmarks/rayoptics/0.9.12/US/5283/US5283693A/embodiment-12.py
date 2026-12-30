"""Zoom lens, 6 elements, 24.7 to 48.5 mm, f/4.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d6, d13, d14
    1: (9.525, 12.285, 0.0, 36.369652),
    2: (3.516, 8.009, 5.442, 38.702244),
    3: (2.0, 1.3, 13.98, 42.363413),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    5: (0.0, -0.0001062, 6.6908e-06, -1.5344e-05, 1.2536e-07, 4.5048e-07, -5.8343e-08, -7.5656e-10, 1.3705e-10, 4.5626e-11, -3.4805e-12),
    10: (0.0, 0.0, 0.00019377, 0.0, -1.4866e-06, 0.0, -3.2963e-08, 0.0, 1.0987e-09, 0.0, -9.1364e-12),
    11: (0.0, 0.0, 0.00027738, 0.0, -1.421e-06, 0.0, 2.506e-08, 0.0, -5.2535e-10, 0.0, 6.9918e-12),
}  # fmt: skip


def rows(d5, d6, d13, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (24.349, 2.059, 1.78831),  # 1
        (10.769, 6.775, None),
        (26.28, 2.612, 1.80518),
        (51.745, 0.035, 1.5179),
        (28.097, d5, None),  # 5
        (0.0, d6, None),
        (0.0, 2.2, None),
        (12.937, 4.404, 1.60311),
        (-91.204, 3.712, None),
        (-21.47, 2.11, 1.84666),  # 10
        (858.222, 2.563, None),
        (-68.446, 2.548, 1.77551),
        (-24.982, d13, None),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
