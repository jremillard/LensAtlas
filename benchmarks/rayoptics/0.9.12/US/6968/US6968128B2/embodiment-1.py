"""Zoom lens, 7 elements, 4.49 to 8.61 mm, f/2.88 to 4.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (7.57, 2.22, 2.64, 1.503394),
    2: (3.93, 2.12, 5.5, 1.500906),
    3: (2.13, 2.18, 8.2, 1.503581),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.27013, 0.00361084, 3.06032e-05, -1.41272e-06, 1.48507e-07),
    6: (0.583107, -0.00156459, -0.000201242, -2.5376e-06, 0.0),
    9: (0.0, 0.0026583, -1.66959e-05, -1.78743e-05, 1.01857e-05),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (23.917, 1.2, 1.74013),  # 1
        (2.886, 1.6, None),
        (5.281, 1.6, 1.84666),
        (9.254, d4, None),
        (0.0, 0.59, None),  # 5
        (4.312, 2.0, 1.68707),
        (-13.96, 0.2, None),
        (38.775, 0.7, 1.83243),
        (4.626, d9, None),
        (21.802, 1.5, 1.48749),  # 10
        (-10.43, d11, None),
        (13.248, 1.5, 1.48749),
        (-137.542, 1.0, None),
        (0.0, 2.61, 1.51633),
        (0.0, d15, None),  # 15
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
