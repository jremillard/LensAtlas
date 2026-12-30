"""Zoom lens, 4 elements, 39.3 to 77.6 mm, f/3.6 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (10.754, 11.930694),
    2: (4.921, 31.570906),
    3: (2.196, 49.667139),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.08607, -7.8212e-05, -5.4025e-07, -1.195e-08, 2.0314e-10, -3.8096e-12),
    3: (0.0057, 3.0998e-05, 3.3398e-07, 9.4506e-10, 0.0, 0.0),
    5: (-0.01407, 4.7405e-05, -2.9894e-07, 6.4291e-09, -5.9906e-11, 2.0875e-14),
    7: (-0.21727, -1.8788e-05, -3.1898e-07, 1.6678e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (18.47, 4.0, 1.84666),  # 1
        (11.545, 4.333, None),
        (39.577, 4.52, 1.5168),
        (-11.521, d4, None),
        (-23.871, 3.142, 1.5834),  # 5
        (-18.796, 5.928, None),
        (-11.123, 1.044, 1.7425),
        (-38.151, d8, None),  # 8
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
