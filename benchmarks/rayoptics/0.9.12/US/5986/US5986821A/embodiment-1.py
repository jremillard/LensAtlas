"""Zoom lens, 7 elements, 29 to 77.5 mm, f/4.17 to 11.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (11.0, 8.1527),
    2: (2.1858, 54.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.09988128, 3.119895859718e-05, -1.913783299728e-07, 9.522636568739e-10, 5.660784551904e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.89149, 1.45, 1.65664),  # 1
        (19.7022, 1.1168, None),
        (-16.15493, 2.75, 1.835),
        (8.6036, 0.0347, None),
        (8.6036, 3.2, 1.497),  # 5
        (-14.75095, 1.9, None),
        (25.68888, 3.2, 1.56778),
        (-13.57956, 0.8, None),
        (0.0, d9, None),
        (-52.37345, 2.75, 1.77473),  # 10
        (-15.28631, 1.9751, None),
        (-11.86457, 0.8, 1.85),
        (-26.48354, 1.4152, None),
        (-14.59937, 0.8, 1.835),
        (-184.08599, d15, None),  # 15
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
