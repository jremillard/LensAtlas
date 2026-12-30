"""Zoom lens, 5 elements, 5.5 to 10.9 mm, f/2.8 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

POSITIONS = {  # d7, d11, d13
    1: (1.71, 0.49, 0.71569),
    2: (0.76, 3.03, 0.73465),
    3: (0.1, 6.62, 0.660737),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.028439, 0.00911709, 0.00700659, 0.0),
    3: (-0.894, -0.00681547, 0.00563263, 0.00581608, 0.0),
    7: (-0.359, -0.00465568, -0.00156716, 0.000186252, -7.145e-05),
    10: (-4.566, -0.0278392, 0.00486515, -0.000540423, 0.0),
}  # fmt: skip


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.55, None),  # 1
        (-2.158, 0.69, 1.497),
        (-2.071, 0.1, None),
        (10.989, 0.6, 1.84666),
        (4.313, 0.12, None),  # 5
        (4.932, 1.16, 1.51633),
        (-2.401, d7, None),
        (-6.483, 0.62, 1.84666),
        (-3.958, 0.79, None),
        (-2.597, 0.6, 1.8061),  # 10
        (61.065, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, d13, None),  # 13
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
