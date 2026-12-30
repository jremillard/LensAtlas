"""Zoom lens, 4 elements, 5.5 to 26.6 mm, f/2.84 to 6.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d9
    1: (29.63, 9.74),
    2: (10.4, 15.0),
    3: (1.2, 27.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000600951, -8.43631e-06, 3.37449e-08),
    2: (0.0, -0.00037201, 2.79016e-05, -6.20166e-07),
    3: (0.0, -0.00109669, 1.28385e-05, -4.91592e-08),
    4: (0.0, -0.000610641, 3.03012e-06, 3.35101e-08),
    6: (0.0, -0.000363773, -1.22811e-05, -8.74615e-07),
    7: (0.0, 0.00168273, -0.000142484, 6.05817e-06),
    8: (0.0, 0.00158428, -8.00129e-06, -1.87986e-06),
    9: (0.0, 0.00215661, 0.000152232, 2.4822e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-60.278, 1.2, 1.883),  # 1
        (7.222, 2.07, None),
        (8.952, 2.08, 1.84666),
        (22.635, d4, None),
        (0.0, 0.8, None),  # 5
        (4.814, 3.81, 1.497),
        (-24.368, 0.0, None),
        (12.21, 0.8, 1.84666),
        (6.177, d9, None),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
