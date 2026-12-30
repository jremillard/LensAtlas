"""Zoom lens, 7 elements, 38.9 to 164.001 mm, f/4.47 to 14.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (0.5, 13.4465, 7.447759),
    2: (6.7265, 6.0676, 32.796814),
    3: (11.0072, 1.1694, 86.245122),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00027681, -2.7538e-06, 2.9234e-08, -3.9489e-11),
    2: (0.0, -0.00027775, -4.5147e-06, 4.2166e-08, 2.9487e-10),
    3: (0.0, 9.1316e-05, -2.2087e-06, -3.4187e-08, 1.019e-09),
    8: (0.0, 0.00020947, 2.1957e-06, -5.7366e-08, 1.3931e-09),
    12: (0.0, 0.00011958, 6.9693e-07, 1.091e-08, -4.4922e-11),
    13: (0.0, 3.6135e-05, 3.121e-06, -3.9286e-08, 3.0345e-10),
    14: (0.0, 1.731e-05, 3.9862e-06, -5.4764e-08, 4.0362e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (22.1708, 2.2613, 1.72916),  # 1
        (18.6761, 0.8323, None),
        (36.7081, 2.7, 1.497),
        (-27.7685, d4, None),
        (-69.9363, 0.4003, 1.762),  # 5
        (14.6709, 0.1, None),
        (10.6462, 3.1974, 1.60562),
        (84.9682, 1.0, None),
        (0.0, 1.9912, None),
        (-91.8482, 1.65, 1.497),  # 10
        (-12.3515, d11, None),
        (-9.6745, 5.0354, 1.84666),
        (-10.2618, 0.155, None),
        (-10.1937, 0.8, 1.618),
        (-132.9302, d15, None),  # 15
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
