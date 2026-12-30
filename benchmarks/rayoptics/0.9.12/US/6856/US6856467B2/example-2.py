"""Zoom lens, 7 elements, 7.955 to 22.808 mm, f/2.77 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (19.33, 7.59, 3.95),
    2: (9.25, 15.76, 2.88),
    3: (2.6, 26.52, 3.37),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.00016845, -2.05627e-06, -1.46955e-08, -7.83704e-10),
    6: (-14.968, -0.000229056, -5.64948e-06, 0.0, 0.0),
    7: (-0.093, -0.00021047, -4.02856e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (102.168, 1.15, 1.7433),  # 1
        (6.93, 3.52, None),
        (13.253, 1.72, 1.84666),
        (26.361, d4, None),
        (0.0, 0.8, None),  # 5
        (31.81, 1.7, 1.58313),
        (-29.05, 0.1, None),
        (6.999, 2.08, 1.6935),
        (14.639, 1.92, 1.84666),
        (5.564, 1.29, None),  # 10
        (103.001, 1.49, 1.48749),
        (-16.422, d12, None),
        (19.178, 2.31, 1.48749),
        (-65.336, d14, None),
        (0.0, 1.3, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 18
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
