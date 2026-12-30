"""Zoom lens, 6 elements, 36.183 to 67.484 mm, f/4.662 to 7.041. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d12
    1: (3.28192, 10.71795, 11.422205),
    2: (11.96239, 2.0, 35.715503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 9.2198e-05, 1.7733e-07, 4.0587e-12, 1.1523e-10),
    11: (0.0, 7.5635e-05, 4.6872e-07, -6.3734e-09, 3.1727e-11),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (14.7652, 2.6, 1.72916),  # 1
        (39.0982, 1.6368, 1.84666),
        (21.421, d3, None),
        (0.0, 2.8842, None),
        (-7.5212, 1.3226, 1.58423),  # 5
        (-9.8985, 0.1, None),
        (-77.1727, 2.0, 1.60311),
        (-16.2564, 0.4, None),
        (-18.3334, 2.5, 1.52542),
        (-11.8898, d10, None),  # 10
        (-14.7576, 1.9, 1.52542),
        (266.6584, d12, None),  # 12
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
