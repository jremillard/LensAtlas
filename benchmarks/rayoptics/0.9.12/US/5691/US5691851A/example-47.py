"""Zoom lens, 13 elements, 29 to 100.99 mm, f/2.91 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18, d24
    1: (8.75, 1.8, 5.02, 9.77, 8.249173),
    2: (6.46, 4.09, 2.73, 4.27, 27.7636),
    3: (3.73, 6.83, 0.0, 0.99, 63.68436),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-28.33, -1.93e-06, 1.313e-07),
}  # fmt: skip


def rows(d4, d9, d12, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-68.08, 1.3, 1.77249),  # 1
        (21.38, 1.52, None),
        (27.45, 2.5, 1.80518),
        (72.6, d4, None),
        (43.77, 1.0, 1.80518),  # 5
        (18.88, 3.1, 1.48749),
        (-100.47, 0.2, None),
        (21.37, 3.0, 1.58312),
        (-62.73, d9, None),
        (-25.6, 1.0, 1.71999),  # 10
        (38.33, 2.5, 1.68893),
        (-56.02, d12, None),
        (0.0, 1.1, None),
        (405.22, 1.8, 1.80518),
        (-49.94, 0.12, None),  # 15
        (130.24, 1.1, 1.84665),
        (22.52, 3.9, 1.48749),
        (-19.77, d18, None),
        (-77.79, 2.2, 1.84665),
        (-31.11, 1.22, None),  # 20
        (-50.83, 1.5, 1.77249),
        (155.32, 4.0, None),
        (-18.6, 1.5, 1.77249),
        (146.9, d24, None),  # 24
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
