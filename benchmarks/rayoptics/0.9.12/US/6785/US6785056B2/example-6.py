"""Zoom lens, 6 elements, 4.593 to 12.88288 mm, f/2.7298 to 4.5086. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (15.32489, 2.0, 1.2),
    2: (3.88201, 3.5, 3.15313),
    3: (1.5, 11.75031, 1.72785),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00021576, 8.8126e-06, -4.3302e-07),
    6: (0.0, -0.0015957, 2.25e-05, -1.45e-05),
    13: (0.0, 0.001762, -4.1021e-05, 2.0115e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (22.6195, 0.7, 1.7725),  # 1
        (6.0587, 2.7, None),
        (6.9219, 1.6, 1.84666),
        (8.0657, d4, None),
        (0.0, 1.2, None),  # 5
        (4.0157, 1.7, 1.6935),
        (-70.6293, 0.2, None),
        (6.1392, 0.6, 1.84666),
        (2.9613, d9, None),
        (9.5613, 1.5, 1.48749),  # 10
        (102.2252, d11, None),
        (-8.1352, 1.5, 1.58913),
        (-5.2208, 0.5, None),
        (0.0, 1.6, 1.54771),
        (0.0, 0.8, None),  # 15
        (0.0, 0.75, 1.51633),
        (0.0, 1.2088, None),  # 17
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
