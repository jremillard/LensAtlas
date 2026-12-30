"""Zoom lens, 18 elements, 17.51 to 82.45 mm, f/4.1 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.87  # no value depends on it

POSITIONS = {  # d5, d14, d21, d26, d32
    1: (2.6, 19.38, 1.47, 9.94, 36.956104),
    2: (19.38, 7.27, 6.61, 4.8, 45.312249),
    3: (35.18, 1.69, 9.64, 1.77, 48.111412),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-29.7172, 1.3541e-05, -2.4478e-08, -4.0312e-11, 1.7289e-13),
    28: (0.03966, 6.6435e-06, -1.2655e-10, 1.2782e-11, -3.6919e-13),
}  # fmt: skip


def rows(d5, d14, d21, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (142.785, 1.8, 1.84666),  # 1
        (53.29, 7.4, 1.7725),
        (1231.404, 0.12, None),
        (46.025, 4.3, 1.734),
        (97.332, d5, None),  # 5
        (85.432, 0.05, 1.52421),
        (75.79, 1.2, 1.7725),
        (12.401, 5.63, None),
        (-53.76, 1.0, 1.7725),
        (22.931, 0.15, None),  # 10
        (18.706, 5.1, 1.74077),
        (-42.374, 0.6, None),
        (-27.795, 1.2, 1.6968),
        (-515.097, d14, None),
        (0.0, 2.5, None),  # 15
        (32.734, 1.2, 1.83481),
        (14.965, 3.0, 1.48749),
        (-56.078, 0.15, None),
        (22.894, 3.11, 1.48749),
        (-22.753, 1.2, 1.84666),  # 20
        (-29.426, d21, None),
        (-51.462, 2.0, 1.84666),
        (-16.056, 0.8, 1.72342),
        (63.175, 4.5, None),
        (-17.145, 1.2, 1.61272),  # 25
        (-29.662, d26, None),
        (97.139, 5.8, 1.58313),
        (-21.571, 0.51, None),
        (1643.873, 4.2, 1.497),
        (-27.147, 1.2, None),  # 30
        (-19.517, 1.5, 1.84666),
        (-40.237, d32, None),  # 32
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
