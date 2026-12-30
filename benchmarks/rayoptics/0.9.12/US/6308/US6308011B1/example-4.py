"""Zoom lens, 7 elements, 5.3 to 15.48 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (16.6, 2.92, 4.057225),
    2: (4.37, 12.49, 4.065263),
    3: (2.21, 17.42, 4.074549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.298105, -0.000153388, -6.35996e-07, -8.48145e-08, -6.59415e-10),
    13: (-56.7479, 0.000512602, 1.80615e-07, 2.84359e-06, -1.39202e-07),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (16.265, 1.4, 1.6935),  # 1
        (7.191, 1.5, None),
        (18.988, 0.8, 1.83481),
        (6.398, 1.52, None),
        (8.26, 2.2, 1.84666),  # 5
        (16.484, d6, None),
        (0.0, 1.5, None),
        (6.755, 3.63, 1.834),
        (-35.118, 0.14, None),
        (-15.971, 1.9, 1.84666),  # 10
        (6.476, 1.13, None),
        (8.623, 2.0, 1.6935),
        (-40.991, d13, None),
        (11.763, 1.4, 1.51823),
        (79.007, 0.65, None),  # 15
        (0.0, 3.44, 1.51633),
        (0.0, d17, None),  # 17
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
