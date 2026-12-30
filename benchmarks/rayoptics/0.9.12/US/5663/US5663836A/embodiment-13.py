"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (30.264, 25.494161),
    2: (13.921, 35.613054),
    3: (3.614, 51.567137),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.0975, -5.5651e-06, 2.9336e-09, -1.5492e-10, 0.0),
    6: (0.0, -2.548e-05, -1.2811e-07, -1.1762e-09, -6.9714e-12),
    11: (0.0242, -5.1143e-05, -2.017e-07, 4.4978e-09, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (138.82, 1.8, 1.83481),  # 1
        (17.227, 5.81, None),
        (24.972, 3.8, 1.80518),
        (49.739, d4, None),
        (0.0, 1.0, None),  # 5
        (11.413, 6.35, 1.51633),
        (-24.42, 1.5, 1.80518),
        (1760.52, 6.06, None),
        (23.054, 3.29, 1.59551),
        (-23.127, 2.18, None),  # 10
        (-10.739, 1.8, 1.804),
        (185.993, d12, None),  # 12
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
