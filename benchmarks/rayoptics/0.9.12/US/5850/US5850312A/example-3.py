"""Zoom lens, 5 elements, 38.9 to 101.9 mm, f/4.61 to 9.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10
    1: (2.47, 16.04, 10.597907),
    2: (2.8, 6.17, 42.093319),
    3: (2.8, 2.35, 74.017078),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.5037e-06, 6.7721e-07, -1.197e-09, 0.0),
    2: (0.0, 0.00013326, 1.3112e-06, 1.2946e-08, 0.0),
    9: (-0.2218, 2.5048e-05, 1.1094e-07, 1.2981e-09, -6.951e-12),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-34.622, 5.0, 1.49241),  # 1
        (-37.255, d2, None),
        (-59.662, 8.01, 1.51633),
        (-9.297, 1.13, 1.84666),
        (-11.556, 1.0, None),  # 5
        (0.0, d6, None),
        (-57.108, 3.76, 1.61293),
        (-19.109, 4.16, None),
        (-12.039, 1.8, 1.755),
        (-304.105, d10, None),  # 10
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
