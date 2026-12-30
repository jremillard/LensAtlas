"""Zoom lens, 8 elements, 20.3 to 58.8 mm, f/4.65 to 8.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12, d16
    1: (4.6408, 0.2, 10.3131, 4.972625),
    2: (3.1266, 0.8852, 5.4827, 19.65667),
    3: (2.541, 0.1907, 2.0, 45.5978),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 5.4433e-06, -1.6121e-07, 2.0065e-09, -3.105e-11),
    8: (0.0, 4.215e-05, 3.7338e-08, -7.3452e-09, -1.8628e-10),
    15: (0.0, 5.9905e-05, 1.3502e-06, -3.4295e-08, 5.334e-10),
}  # fmt: skip


def rows(d2, d8, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (144.6501, 1.32, 1.6968),  # 1
        (13.5156, d2, None),
        (14.0724, 5.3, 1.59551),
        (-65.5683, 1.8, None),
        (-13.4892, 3.799, 1.8044),  # 5
        (100.9235, 0.15, None),
        (27.5226, 3.3, 1.48749),
        (-15.2438, d8, None),
        (29.8777, 5.7, 1.54771),
        (-7.3236, 1.2, 1.8061),  # 10
        (-13.0724, 0.8, None),
        (0.0, d12, None),
        (-24.275, 2.94, 1.60342),
        (-11.9884, 2.869, None),
        (-8.8133, 1.8, 1.72916),  # 15
        (-490.0, d16, None),  # 16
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
