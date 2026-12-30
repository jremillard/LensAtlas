"""Zoom lens, 10 elements, 5.943 to 16.81 mm, f/2.78 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d14, d18, d26
    1: (13.36848, 1.20001, 3.77787, 0.606674),
    2: (6.13267, 7.37871, 4.83497, 0.606921),
    3: (1.2, 1.20001, 15.94635, 0.607237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (1.1743, -0.00013249, -4.7665e-06, 2.9209e-07, -1.1127e-08),
    9: (-0.3336, -0.0001877, -1.395e-06, -3.0304e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (18.2386, 0.8, 1.882997),  # 1
        (5.9551, 1.6, None),
        (0.0, 7.5, 1.882997),
        (0.0, 0.3, None),
        (-31.3479, 0.8, 1.882997),  # 5
        (16.1389, 1.6, 1.79491),
        (-24.1994, d7, None),
        (0.0, 0.2, None),
        (6.2196, 1.9, 1.589129),
        (165.2149, 0.6, None),  # 10
        (11.7521, 1.1, 1.84666),
        (5.5828, 0.9, None),
        (40.2427, 1.3, 1.696797),
        (-24.8864, d14, None),
        (11.1489, 1.3, 1.496999),  # 15
        (25.9685, 0.2, None),
        (9.9685, 2.5, 1.84666),
        (6.9094, d18, None),
        (11.8715, 0.8, 1.882997),
        (7.4982, 1.8, None),  # 20
        (15.5832, 1.7, 1.696797),
        (-23.5742, 0.5, None),
        (0.0, 1.66, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
