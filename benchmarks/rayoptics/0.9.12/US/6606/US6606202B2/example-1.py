"""Zoom lens, 12 elements, 4.32 to 42.02 mm, f/1.65 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d24
    1: (0.84, 20.6, 3.44, 3.49, 1.782887),
    2: (3.67, 17.76, 2.91, 4.02, 1.784041),
    3: (15.02, 6.42, 1.12, 5.81, 1.777477),
    4: (19.75, 1.69, 4.12, 2.81, 1.776377),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.70131, -1.8642e-05, -2.0047e-07, 1.5637e-08, -1.9706e-10),
}  # fmt: skip


def rows(d5, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (45.054, 1.4, 1.84666),  # 1
        (25.429, 6.96, 1.48749),
        (-171.864, 0.2, None),
        (21.42, 3.55, 1.7725),
        (56.119, d5, None),  # 5
        (62.351, 0.6, 1.84666),
        (5.298, 2.81, None),
        (-14.229, 0.5, 1.7859),
        (137.803, 0.2, None),
        (11.94, 2.74, 1.84666),  # 10
        (-11.94, 0.5, 1.60311),
        (19.515, d12, None),
        (0.0, 3.3, None),
        (12.798, 1.89, 1.8061),
        (99.912, 3.83, None),  # 15
        (22.767, 0.5, 1.84666),
        (7.926, 2.7, 1.48749),
        (-33.906, 1.01, None),
        (0.0, d19, None),
        (13.355, 2.66, 1.7859),  # 20
        (-13.355, 0.5, 1.84666),
        (175.611, d22, None),
        (0.0, 3.6, 1.51633),
        (0.0, d24, None),  # 24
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
