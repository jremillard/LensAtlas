"""Zoom lens for a digital camera, 4.9-9.91 mm, embodiment 1, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (17.01, 4.15, 2.3, 0.53),
    2: (8.01, 6.05, 2.88, 0.53),
    3: (5.04, 8.79, 2.14, 0.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (165.74698, 0.000715252, -2.59764e-05, 1.55316e-06, -4.74677e-08),
    4: (-95.034438, -0.000384874, 6.76731e-06, -1.85846e-07, -1.62344e-08),
    9: (43.188524, 0.00175293, -0.000241048, 8.51421e-05, -1.33531e-05),
    10: (2.30074, -0.00117897, -0.000161996, 8.03407e-06, 2.0527e-06),
    11: (-8.036806, -0.00785501, 0.00058678, -5.9076e-05, 3.36693e-06),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-45.441, 0.8, 1.62041),  # 1
        (5.827, 1.55, None),
        (59.089, 2.4, 1.607),
        (-26.514, d4, None),
        (0.0, 1.1, None),  # 5
        (4.815, 3.3, 1.60311),
        (-10.018, 0.23, None),
        (-8.713, 1.2, 1.607),
        (15.985, d9, None),
        (-6.7, 1.22, 1.5247),  # 10
        (-5.029, d11, None),
        (0.0, 1.13, 1.5168),
        (0.0, 1.33, None),
        (0.0, 0.8, 1.5168),
        (0.0, d15, None),  # 15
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
