"""Zoom lens for a video or digital camera, 12 elements, 4.4 to 30 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3, d11, d20, d22, d26
    1: (0.5, 38.38, 4.65, 5.16, -0.0004),
    2: (7.04, 12.75, 2.26, 13.44, 0.003),
    3: (18.76, 3.5, 2.0, 21.61, -0.0039),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (248.93, -8.9732e-07, -1.2514e-08, 4.8921e-11, -2.9352e-13),
    13: (11.498, 2.7726e-05, 4.9722e-07, -2.4286e-08, 1.3688e-10),
}  # fmt: skip


def rows(d3, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (29.804, 1.0, 1.84666),  # 1
        (21.084, 6.0, 1.6935),
        (236.755, d3, None),
        (38.483, 0.6, 1.7725),
        (8.173, 3.1, None),  # 5
        (30.375, 0.6, 1.7725),
        (11.479, 2.2, None),
        (-3015.661, 0.6, 1.7725),
        (17.148, 1.3, None),
        (15.376, 2.3, 1.84666),  # 10
        (90.502, d11, None),
        (15.559, 2.5, 1.6935),
        (-74.931, 0.2, None),
        (11.66, 3.8, 1.6968),
        (-10.977, 0.6, 1.8061),  # 15
        (12.234, 1.5, None),
        (28.251, 1.0, 1.84666),
        (11.055, 1.0, None),
        (70.62, 1.8, 1.58913),
        (-15.712, d20, None),  # 20
        (21.937, 1.8, 1.48749),
        (-165.321, d22, None),
        (0.0, 1.75, 1.5488),
        (0.0, 0.2, None),
        (0.0, 1.75, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
