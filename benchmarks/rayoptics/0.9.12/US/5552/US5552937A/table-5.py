"""Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.68 mm, f/2.058 to 3.434. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (12.275, 0.6, 3.318659),
    2: (3.781, 4.67, 3.325137),
    3: (1.589, 7.715, 3.331911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000352, 5.763e-06, -2.113e-07, 4.373e-09),
    8: (0.0, -0.0009794, -1.668e-05, -1.536e-06, -2.046e-07),
    9: (0.0, -2.321e-05, -2.013e-05, -1.278e-06, -1.492e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (21.638, 1.0, 1.72),  # 1
        (6.101, 1.54, None),
        (29.47, 0.8, 1.7725),
        (4.592, 1.75, None),
        (7.155, 2.0, 1.80518),  # 5
        (14.443, d6, None),
        (0.0, 1.0, None),
        (6.013, 2.5, 1.58904),
        (-13.033, 0.1, None),
        (16.018, 2.2, 1.58913),  # 10
        (-16.33, 0.6, 1.7552),
        (4.478, 0.28, None),
        (7.231, 1.8, 1.54072),
        (-10.888, d14, None),
        (0.0, 4.5, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
