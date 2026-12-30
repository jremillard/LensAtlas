"""Zoom lens, 10 elements, 4.450 to 41.830 mm, f/3.156 to 5.710. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19
    1: (0.804, 13.178, 4.121, 3.122),
    2: (8.548, 5.753, 11.039, 3.0),
    3: (18.569, 1.0, 14.448, 2.128),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.65396, -5.364244e-06, 1.019051e-08, 0.0, 0.0),
    5: (-50.0, -3.995928e-06, 1.324739e-08, 0.0, 0.0),
    8: (-17.47272, -0.0005380284, 6.459203e-05, -1.826165e-06, 2.207213e-08),
    9: (-9.67537, 0.0006443796, 3.352423e-05, -8.687407e-07, 0.0),
    13: (-0.82493, 0.0003811616, -6.217054e-06, 1.928185e-05, -3.307176e-07),
    14: (-9.84891, 0.0007199459, 5.683928e-06, 1.919705e-05, 0.0),
    18: (-35.221432, 0.0, 0.0, 0.0, 0.0),
    19: (0.97896, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (23.874, 0.9, 1.92286),  # 1
        (17.548, 2.84, 1.496997),
        (55.6, 0.1, None),
        (25.753, 2.08, 1.823971),
        (91.0, d5, None),  # 5
        (-277.233, 0.6, 1.884126),
        (6.255, 2.4, None),
        (-40.582, 0.5, 1.792856),
        (9.858, 0.26, None),
        (9.32, 1.72, 1.92286),  # 10
        (99.0, d11, None),
        (0.0, 0.3, None),
        (4.617, 1.61, 1.582273),
        (-14.455, 0.12, None),
        (5.622, 1.33, 1.660467),  # 15
        (-100.0, 0.47, 1.852471),
        (3.234, d17, None),
        (30.373, 1.76, 1.6935),
        (-14.0, d19, None),
        (0.0, 0.3, 1.516798),  # 20
        (0.0, 0.3, None),
        (0.0, 0.5, 1.516798),
        (0.0, 0.4, None),  # 23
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
