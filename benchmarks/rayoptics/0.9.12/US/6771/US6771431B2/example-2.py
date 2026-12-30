"""Zoom lens, 9 elements, 1 to 2.88 mm, f/2.87 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d19
    1: (2.83, 0.83, 0.410252),
    2: (0.8, 2.14, 0.401883),
    3: (0.28, 3.09, 0.403585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.132227, -0.11474, -0.104956, -0.17162, -0.226487),
}  # fmt: skip


def rows(d8, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (5.137, 0.44, 1.772499),  # 1
        (-53.451, 0.07, None),
        (8.156, 0.15, 1.712995),
        (1.815, 0.53, None),
        (-6.491, 0.15, 1.670029),  # 5
        (1.561, 0.38, None),
        (1.931, 0.33, 1.84666),
        (3.509, d8, None),
        (0.842, 0.4, 1.74013),
        (2.563, 0.1, 1.805181),  # 10
        (0.774, 0.18, None),
        (0.0, 0.09, None),
        (3.209, 0.25, 1.772499),
        (-3.092, d14, None),
        (8.08, 0.3, 1.772499),  # 15
        (-2.321, 0.09, 1.84666),
        (-5.875, 0.52, None),
        (0.0, 0.36, 1.51633),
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
