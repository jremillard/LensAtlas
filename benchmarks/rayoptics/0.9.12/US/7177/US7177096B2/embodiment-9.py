"""Zoom lens, 5 elements, 4.70 to 14.10 mm, f/3.5 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (9.09, 5.3, 1.027461),
    2: (4.81, 6.99, 1.02738),
    3: (0.41, 12.19, 1.042444),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00034448, -1.2838e-07, 4.2197e-06),
    4: (0.0, -0.0005, 0.0, 0.0),
    6: (0.0, -0.00036281, -1.9407e-05, 0.0),
    9: (0.0, 0.0060287, 0.0010162, 2.2e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (31.583, 0.5, 1.85),  # 1
        (3.912, 1.34, None),
        (8.149, 0.89, 1.84666),
        (21.546, d4, None),
        (0.0, 0.2, None),  # 5
        (3.882, 1.25, 1.82305),
        (250.0, 1.4, 1.74649),
        (2.363, 1.6, 1.58636),
        (18.868, d9, None),
        (0.0, 0.9, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
