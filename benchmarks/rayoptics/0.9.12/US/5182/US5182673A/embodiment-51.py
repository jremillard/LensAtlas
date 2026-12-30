"""Zoom lens, 9 elements, 36 to 101.997 mm, f/2.59 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d12, d18
    1: (26.716, 1.0, 8.816, 8.748284),
    2: (9.92, 7.0, 2.816, 18.67935),
    3: (0.8, 8.816, 1.0, 33.95716),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.029427, 3.40132e-06, 4.98623e-09, -1.30319e-11, -1.9272e-15),
    7: (-1.311644, -1.7988e-05, -8.67239e-08, -6.90676e-10, 2.39123e-12),
    17: (-0.237038, 3.81717e-06, 1.46382e-07, -1.66607e-09, 8.33783e-12),
}  # fmt: skip


def rows(d4, d11, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-62.449, 1.0, 1.883),  # 1
        (39.714, 0.844, None),
        (41.598, 4.89, 1.84666),
        (1048.754, d4, None),
        (20.355, 8.725, 1.51728),  # 5
        (-131.935, 0.8, None),
        (22.74, 3.957, 1.497),
        (-74.614, 0.632, None),
        (-42.562, 1.0, 1.878),
        (18.87, 10.282, 1.48749),  # 10
        (-21.821, d11, None),
        (0.0, d12, None),
        (-129.987, 3.496, 1.84666),
        (-18.338, 0.1, None),
        (-21.509, 1.0, 1.883),  # 15
        (-1737.54, 6.969, None),
        (-10.739, 1.0, 1.755),
        (-31.08, d18, None),  # 18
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
