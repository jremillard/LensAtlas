"""Zoom lens, 5 elements, 1 to 3.15 mm, f/2.85 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d13
    1: (3.89, 0.53, 0.735849),
    2: (0.73, 1.95, 0.728572),
    3: (0.45, 2.35, 0.721194),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.20367, 0.0330556, 0.00780093, -0.00628237, 0.000751183),
    8: (-0.502004, -0.0286958, -0.0557241, 0.0416164, -0.0439216),
    11: (3.95146, 0.126054, -0.0370316, 1.11331, -8.41197),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (2.917, 0.27, 1.772499),  # 1
        (1.371, 0.36, None),
        (2.803, 0.21, 1.693501),
        (1.268, 0.64, None),
        (1.712, 0.4, 1.698947),  # 5
        (2.503, d6, None),
        (0.0, 0.29, None),
        (1.127, 0.69, 1.583126),
        (-2.352, 0.04, None),
        (306.001, 0.72, 1.84666),  # 10
        (1.745, d11, None),
        (0.0, 0.83, 1.51633),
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
