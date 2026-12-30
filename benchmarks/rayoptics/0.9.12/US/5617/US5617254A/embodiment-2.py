"""Zoom lens, 6 elements, 36.065 to 67.95 mm, f/4.5 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (10.308, 11.40889),
    2: (5.666, 25.35733),
    3: (2.284, 44.50386),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.49367, -9.42612e-05, -6.47699e-07, 2.38169e-08, -5.99239e-10),
    10: (3.06249, 6.50446e-05, 3.85475e-07, 2.9981e-09, -5.5204e-12),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (11.58, 1.82, 1.53172),  # 1
        (19.642, 1.37, None),
        (-12.337, 1.69, 1.8061),
        (-54.331, 0.35, None),
        (-25.437, 1.73, 1.48749),  # 5
        (-12.596, 0.1, None),
        (51.698, 2.31, 1.5168),
        (-14.64, 0.5, None),
        (0.0, d9, None),
        (-25.013, 1.96, 1.80518),  # 10
        (-18.525, 4.39, None),
        (-10.284, 1.5, 1.7433),
        (-41.493, d13, None),  # 13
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
