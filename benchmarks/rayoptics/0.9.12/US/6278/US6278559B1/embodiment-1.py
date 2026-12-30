"""Zoom lens, 25 elements, 7.61 to 148 mm, f/2.3 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.38  # no value depends on it

POSITIONS = {  # d18, d24, d26, d29, d50
    1: (1.63, 3.38, 67.4, 9.1, 9.825875),
    2: (47.53, 3.29, 15.58, 15.11, 9.805378),
    3: (69.23, 3.06, 7.26, 1.96, 9.8214),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (-0.0037054, -2.641611e-06, -7.798748e-10, -9.115991e-12, -9.674797e-15),
}  # fmt: skip


def rows(d18, d24, d26, d29, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (-3936.402, 2.1, 1.7725),  # 1
        (82.257, 18.51, None),
        (-251.615, 1.9, 1.7725),
        (322.861, 1.0, None),
        (130.57, 7.41, 1.84665),  # 5
        (871.328, 1.48, None),
        (344.838, 7.2, 1.43387),
        (-260.791, 18.49, None),
        (304.877, 2.0, 1.84665),
        (92.623, 0.42, None),  # 10
        (96.945, 13.75, 1.5924),
        (-227.899, 0.2, None),
        (154.413, 7.56, 1.43387),
        (-875.358, 0.2, None),
        (119.058, 8.56, 1.43387),  # 15
        (0.0, 0.2, None),
        (79.681, 6.73, 1.5924),
        (190.688, d18, None),
        (38.708, 1.2, 1.816),
        (18.029, 3.47, None),  # 20
        (74.369, 1.94, 1.816),
        (38.883, 3.28, None),
        (-43.626, 1.2, 1.816),
        (26.627, d24, None),
        (32.468, 3.63, 1.84665),  # 25
        (-469.93, d26, None),
        (-29.956, 1.0, 1.7725),
        (49.803, 2.54, 1.80517),
        (-159.775, d29, None),
        (0.0, 2.16, None),  # 30
        (119.977, 4.61, 1.53171),
        (-39.653, 0.2, None),
        (58.391, 3.47, 1.5168),
        (-242.029, 0.3, None),
        (42.108, 6.14, 1.497),  # 35
        (-42.108, 1.7, 1.79951),
        (51.868, 38.99, None),
        (124.509, 4.06, 1.51454),
        (-46.554, 0.3, None),
        (24.337, 7.13, 1.48749),  # 40
        (-48.082, 1.5, 1.8348),
        (18.653, 3.57, None),
        (29.566, 7.56, 1.5168),
        (-21.885, 1.5, 1.816),
        (303.1, 0.15, None),  # 45
        (52.619, 7.25, 1.51741),
        (-24.197, 1.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, d50, None),  # 50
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
