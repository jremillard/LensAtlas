"""Zoom lens, 6 elements, 6.3 to 17.96 mm, f/2.82 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d11, d13, d17
    1: (16.487, 1.113, 8.773, 0.5880827),
    2: (8.175, 10.432, 5.406, 0.5869082),
    3: (1.98, 19.676, 4.491, 0.582719),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00055687902, -1.2374547e-05, 1.2988854e-07, -1.055562e-10),
    2: (0.0, 1.3716209e-05, -9.1950299e-06, -8.0543371e-07, 0.0),
    6: (0.0, -0.00049267353, -2.6116803e-06, -4.0517655e-07, 1.5058552e-08),
    10: (0.0, 6.7619292e-05, 1.9818573e-05, 2.1955253e-06, 0.0),
    11: (0.0, -0.00022249106, 1.1659038e-06, 1.728275e-06, 0.0),
    12: (0.0, -0.00058296207, -5.6813869e-06, 8.0719309e-07, 0.0),
    13: (0.0, -0.00032961992, -4.760593e-06, 5.3506872e-07, 8.2654839e-10),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-25.0, 1.8, 1.53048),  # 1
        (5.56, 3.2, None),
        (10.435, 2.4, 1.62017),
        (24.828, d4, None),
        (0.0, 0.4, None),  # 5
        (7.9, 3.021, 1.53048),
        (-18.816, 1.105, None),
        (24.905, 1.747, 1.84666),
        (6.5, 1.086, None),
        (27.546, 1.536, 1.53048),  # 10
        (-11.298, d11, None),
        (-18.638, 2.6, 1.53048),
        (-10.5, d13, None),
        (0.0, 0.5, 1.54426),
        (0.0, 1.0, None),  # 15
        (0.0, 0.5, 1.5168),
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
