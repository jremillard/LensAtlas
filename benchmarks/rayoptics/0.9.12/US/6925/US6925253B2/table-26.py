"""Zoom lens for a digital still camera, 5.299-15.931 mm, f/2.72-4.8, table 26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19
    1: (19.243, 3.898, 1.0, 2.519825),
    2: (7.539, 8.712, 1.0, 2.519938),
    3: (0.8, 17.046, 1.0, 2.519624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.349956, -2.06432e-05, -2.74808e-06, 1.3043e-07, -3.07567e-09),
    8: (-0.139879, -0.000132646, 4.01355e-06, -6.81505e-07, 3.01305e-08),
    13: (0.0, -0.000291528, -9.51726e-06, -8.38223e-07, 4.94365e-08),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.701, 1.2, 1.66549),  # 1
        (6.435, 2.415, None),
        (432.478, 1.15, 1.755),
        (19.593, 2.643, None),
        (15.29, 2.146, 1.74077),  # 5
        (51.063, d6, None),
        (0.0, 1.5, None),
        (7.968, 2.2, 1.66549),
        (0.0, 0.729, None),
        (10.478, 2.2, 1.6968),  # 10
        (50.596, 0.98, 1.80518),
        (5.509, 0.972, None),
        (22.296, 2.0, 1.60602),
        (-66.133, d14, None),
        (24.264, 0.6, 1.69895),  # 15
        (12.584, 1.9, 1.6968),
        (-53.311, d17, None),
        (0.0, 2.22, 1.5168),
        (0.0, d19, None),  # 19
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
