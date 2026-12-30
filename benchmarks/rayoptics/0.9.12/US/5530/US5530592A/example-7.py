"""Zoom lens, 12 elements, 1 to 10 mm, f/1.65 to 1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d17, d27
    1: (0.25, 5.35, 2.49, 0.712156),
    2: (3.3, 2.3, 1.92, 1.285218),
    3: (5.33, 0.27, 2.49, 0.718202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (9.785, 0.000882, 0.002131, -2.658e-05, 0.0002341),
}  # fmt: skip


def rows(d6, d12, d17, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (12.989, 0.285, 1.80518),  # 1
        (6.175, 0.257, None),
        (7.871, 0.803, 1.497),
        (-80.049, 0.089, None),
        (5.647, 0.857, 1.6968),  # 5
        (85.989, d6, None),
        (4.788, 0.142, 1.883),
        (1.628, 0.691, None),
        (-2.589, 0.142, 1.6968),
        (2.635, 0.178, None),  # 10
        (3.131, 0.357, 1.84666),
        (-21.153, d12, None),
        (0.0, 0.267, None),
        (8.729, 0.678, 1.61293),
        (-1.896, 0.046, None),  # 15
        (-1.765, 0.142, 1.7725),
        (-12.326, d17, None),
        (-28.412, 0.464, 1.48749),
        (-4.142, 0.026, None),
        (8.004, 0.16, 1.84666),  # 20
        (2.872, 0.678, 1.48749),
        (-12.333, 0.026, None),
        (3.713, 0.535, 1.51633),
        (-11.186, 0.714, None),
        (0.0, 0.446, 1.51633),  # 25
        (0.0, 3.571, 1.60342),
        (0.0, d27, None),  # 27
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
