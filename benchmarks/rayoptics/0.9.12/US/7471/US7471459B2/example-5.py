"""Zoom lens, 6 elements, 6.812 to 19.749 mm, f/3.33 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (12.84, 3.15, 3.85),
    2: (5.76, 2.84, 7.17),
    3: (0.92, 3.65, 10.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.000275036, -3.0784e-05, 1.58082e-06, -3.2907e-08),
    4: (0.0, -0.000371542, -3.4321e-05, 2.04735e-06, -5.01217e-08),
    6: (0.0, -0.000417928, 2.46517e-05, 2.80412e-06, -3.23125e-07),
    9: (0.0, 0.00485479, 0.000460043, -8.22251e-06, 1.98515e-05),
    10: (0.0, -0.0024764, -0.000234974, 0.00018885, -1.61128e-05),
    11: (0.0, -0.00193357, -0.000152885, 0.000129934, -1.10625e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-123.809, 0.7, 1.883),  # 1
        (6.941, 0.99, None),
        (9.801, 1.63, 1.84666),
        (29.771, d4, None),
        (0.0, -0.52, None),  # 5
        (3.591, 1.97, 1.497),
        (-23.495, 0.5, 1.92286),
        (-93.239, 1.79, 1.51633),
        (-160.642, d9, None),
        (-16.79, 0.8, 1.50913),  # 10
        (22.686, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 15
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
