"""Zoom lens, 12 elements, 4.7 to 44.7 mm, f/3.51 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19, d21
    1: (0.6, 15.09, 1.19, 4.69, 1.01649),
    2: (7.67, 3.96, 1.76, 8.68, 1.02665),
    3: (16.36, 2.18, 14.66, 3.0, 1.015042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 2.217e-05, -1.244e-08, -4.2e-10, 5.513e-12, -2.452e-14),
    16: (0.0, -0.006004, -0.0005872, 1.29e-05, -9.19e-06, 0.0),
    17: (0.0, -0.004024, -0.0004162, 2.001e-05, 0.0, 0.0),
    18: (0.0, -0.0001659, -1.428e-05, -9.612e-08, 0.0, 0.0),
    19: (0.0, -0.0001332, -3.142e-05, 6.768e-07, -8.926e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (15.706, 0.7, 1.846663),  # 1
        (13.402, 0.01, 1.514),
        (13.402, 4.71, 1.496997),
        (-117.677, d4, None),
        (-135.042, 0.7, 1.903658),  # 5
        (6.583, 3.0, None),
        (-25.439, 0.55, 1.620409),
        (7.712, 0.01, 1.514),
        (7.712, 1.91, 1.92286),
        (50.556, d10, None),  # 10
        (0.0, 0.5, None),
        (4.012, 3.43, 1.56384),
        (-25.477, 0.01, 1.514),
        (-25.477, 0.8, 1.846663),
        (8.969, 0.53, None),  # 15
        (7.087, 1.0, 1.903658),
        (7.008, d17, None),
        (12.384, 2.14, 1.72916),
        (-62.324, d19, None),
        (0.0, 1.5, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
