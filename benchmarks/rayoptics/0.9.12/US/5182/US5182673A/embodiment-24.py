"""Zoom lens, 9 elements, 35.999 to 101.994 mm, f/2.63 to 5.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (27.671, 7.134456),
    2: (10.812, 17.17934),
    3: (0.8, 34.08064),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.494716, -6.62718e-06, -3.72473e-08, -1.36371e-10, -2.08334e-13),
    16: (-0.191188, 1.12799e-05, 2.22942e-07, -1.76482e-09, 8.54466e-12),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-91.646, 1.0, 1.835),  # 1
        (34.451, 1.962, None),
        (38.127, 3.846, 1.84666),
        (135.124, d4, None),
        (19.38, 6.651, 1.56013),  # 5
        (-527.865, 0.8, None),
        (20.824, 4.502, 1.5231),
        (-74.899, 0.23, None),
        (-61.063, 1.0, 1.8503),
        (13.238, 4.433, 1.48749),  # 10
        (-102.437, 1.646, None),
        (0.0, 15.742, None),
        (83.028, 4.838, 1.74),
        (-27.938, 1.0, 1.8042),
        (-408.8, 6.688, None),  # 15
        (-13.369, 1.0, 1.497),
        (-114.746, d17, None),  # 17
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
