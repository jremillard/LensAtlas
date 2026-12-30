"""Zoom lens, 4 elements, 4.38 to 8.45 mm, f/2.84 to 3.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9
    1: (6.59, 2.77),
    2: (3.46, 4.13),
    3: (1.42, 5.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00317076, -0.000137514, 1.96035e-06),
    2: (0.0, 0.00308247, 0.000363679, -3.34382e-05),
    3: (0.0, -0.00189408, 0.000205447, -6.40061e-06),
    4: (0.0, -0.00203988, 0.000130917, -2.56924e-06),
    6: (0.0, -0.00161253, -7.47302e-05, -2.30842e-05),
    7: (0.0, 0.00313913, -0.00153242, 0.000198597),
    8: (0.0, -0.0143433, -0.00219219, 6.46815e-05),
    9: (0.0, -0.0154578, -0.00119883, 0.000238275),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (72.039, 1.2, 1.883),  # 1
        (4.217, 1.62, None),
        (5.885, 1.27, 1.84666),
        (9.267, d4, None),
        (0.0, 0.8, None),  # 5
        (3.053, 3.93, 1.497),
        (-6.282, 0.0, None),
        (6.618, 0.8, 1.84666),
        (3.348, d9, None),
        (0.0, 1.44, 1.54771),  # 10
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 13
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
