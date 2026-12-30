"""Zoom lens, 7 elements, 7.3 to 20.94 mm, f/3.65 to 6.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d14, d18
    1: (13.4, 0.5, 0.4426128),
    2: (5.66, 3.96, 0.3455688),
    3: (1.35, 9.49, 0.2013593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    8: (0.0, -0.000864755, 5.61637e-05, -3.89544e-05, 8.64668e-06, -1.51626e-06, 1.59138e-07, -7.72594e-09),
    9: (0.0, -0.00062469, 0.000166107, -9.55553e-05, 2.66903e-05, -4.90176e-06, 5.00319e-07, -2.15849e-08),
    13: (0.0, -0.00991816, 0.000420993, -6.02031e-05, 1.9537e-06, 0.0, 0.0, 0.0),
    14: (0.0, -0.009004, 0.000700474, -9.90318e-05, 1.10701e-05, -9.07186e-07, 4.50373e-08, -9.47655e-10),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (15.491, 1.0, 1.72824),  # 1
        (5.548, 2.33, None),
        (-24.226, 1.0, 1.63095),
        (14.706, 0.1, None),
        (9.95, 2.14, 1.80517),  # 5
        (178.49, d6, None),
        (0.0, 0.3, None),
        (8.444481, 1.87, 1.52539),
        (-10.652914, 0.1, None),
        (16.876, 1.75, 1.50784),  # 10
        (-9.869, 1.89, 1.79801),
        (34.275, 8.52, None),
        (-37.369347, 1.05, 1.52539),
        (20.919732, d14, None),
        (0.0, 0.5, 1.51679),  # 15
        (0.0, 0.5, None),
        (0.0, 0.6, 1.51632),
        (0.0, d18, None),  # 18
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
