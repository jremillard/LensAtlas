"""Zoom lens, 6 elements, 6 to 17.82 mm, f/2.65 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (8.72, 3.91, 2.38, 1.005654),
    2: (1.54, 13.71, 0.94, 0.99272),
    3: (0.72, 16.19, 0.82, 0.990074),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00047213, 1.36909e-05, -1.60809e-07),
    2: (-1.30721, 0.00137255, 1.84274e-05, 1.09018e-06),
    6: (-0.329927, -3.17633e-05, -1.88218e-05, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (12.441, 1.2, 1.882997),  # 1
        (3.777, 1.3, None),
        (5.769, 1.8, 1.84666),
        (9.5, d4, None),
        (0.0, -0.45, None),  # 5
        (3.917, 1.8, 1.882997),
        (102.584, 0.6, 1.805181),
        (3.188, 0.6, None),
        (11.097, 1.2, 1.696797),
        (-15.021, d10, None),  # 10
        (19.734, 1.3, 1.696797),
        (-56.534, d12, None),
        (0.0, 1.9, 1.51633),
        (0.0, d14, None),  # 14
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
