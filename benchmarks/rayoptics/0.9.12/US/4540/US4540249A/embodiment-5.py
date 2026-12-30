"""Zoom lens, 10 elements, 21.5 to 40.43 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (28.13, 41.18),
    2: (0.79, 60.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.345e-05, 2.447e-09, 3.162e-11, 3.393e-14),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (64.249, 2.4, 1.78797),  # 1
        (23.675, 4.35, None),
        (44.977, 2.0, 1.49823),
        (22.143, 4.0, None),
        (38.293, 2.0, 1.78797),  # 5
        (23.472, 8.85, None),
        (30.745, 3.0, 1.72825),
        (64.848, d8, None),
        (82.52, 1.8, 1.6727),
        (-82.687, 1.0, None),  # 10
        (0.0, 2.0, None),
        (27.869, 3.0, 1.6223),
        (-20.53, 1.0, 1.79631),
        (39.101, 0.1, None),
        (27.071, 5.0, 1.54739),  # 15
        (-285.62, 4.17, None),
        (125.878, 1.5, 1.80518),
        (21.151, 2.0, None),
        (186.118, 5.0, 1.62041),
        (-24.269, d20, None),  # 20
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
print(json.dumps(out))
