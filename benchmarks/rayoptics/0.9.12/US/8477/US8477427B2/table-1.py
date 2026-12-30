"""Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.35 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d16, d18
    1: (21.19423, 1.78577, 9.57679, 5.00019),
    2: (8.53464, 3.26871, 15.50852, 5.000506),
    3: (0.99644, 5.79284, 25.60507, 5.001398),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4692, 3.1885e-06, 1.658e-07, -2.3601e-09, 1.0594e-11),
    15: (-10.4484, 2.7519e-06, 2.9787e-06, -1.6951e-07, 5.2871e-09),
}  # fmt: skip


def rows(d6, d15, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (36.0024, 1.0, 1.864),  # 1
        (8.7029, 4.9872, None),
        (154.7731, 1.0, 1.651),
        (25.0298, 2.1744, None),
        (20.2406, 2.4, 1.84666),  # 5
        (68.0762, d6, None),
        (21.7375, 1.5448, 1.816),
        (86.5655, 1.0, None),
        (0.0, 1.0, None),
        (12.1294, 2.0, 1.755),  # 10
        (-49.2501, 4.0, 2.0033),
        (49.9954, 1.1718, None),
        (59.1641, 1.0, 1.883),
        (6.7205, 3.8, 1.497),
        (-23.6706, d15, None),  # 15
        (0.0, d16, None),
        (0.0, 3.07, 1.5168),
        (0.0, d18, None),  # 18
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
