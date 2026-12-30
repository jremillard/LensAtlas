"""Zoom projection lens, 14 elements, 15.91 to 30.78 mm, f/2.29 to 3.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d13, d24, d28
    1: (6.41, 24.73, 34.0, 0.4004116),
    2: (4.44, 11.15, 43.79, 0.3172463),
    3: (3.35, 0.79, 57.77, 0.1286258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.11826, 4.26516e-05, -9.49208e-08, 1.42583e-09, -9.15188e-12, 3.1822e-14),
    19: (10.047, 2.01054e-05, 3.68014e-09, 2.088e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d13, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (60.459, 2.0, 1.8061),  # 1
        (14.751, 5.85, None),
        (-23.9, 1.4, 1.84666),
        (34.61, 5.44, 1.72825),
        (-17.855, 0.88, None),  # 5
        (-15.437, 1.46, 1.8042),
        (-44.323, 0.2, None),
        (0.0, 2.6, 1.84666),
        (-37.03, d9, None),
        (-15.711, 1.4, 1.8042),  # 10
        (-23.734, 0.2, None),
        (0.0, 2.03, 1.72342),
        (-64.695, d13, None),
        (32.763, 4.95, 1.497),
        (-67.053, 0.2, None),  # 15
        (69.008, 2.5, 1.48749),
        (-563.104, 8.51, None),
        (-27.396, 4.2, 1.8061),
        (-61.583, 5.15, None),
        (-348.537, 3.71, 1.5168),  # 20
        (-26.991, 0.2, None),
        (123.928, 1.4, 1.834),
        (20.896, 6.89, 1.4565),
        (-36.431, d24, None),
        (-100.0, 3.0, 1.7725),  # 25
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d28, None),  # 28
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
