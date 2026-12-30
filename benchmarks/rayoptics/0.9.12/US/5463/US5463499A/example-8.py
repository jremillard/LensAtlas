"""Zoom lens, 6 elements, 39.18 to 87 mm, f/3.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (7.9, 12.81),
    2: (3.29, 33.57),
    3: (1.52, 51.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000144226, -3.88663e-07, 0.0, 5.73274e-11),
    3: (0.0, -0.000167675, 0.0, 5.03068e-09, 0.0),
    4: (0.0, -2.28439e-05, -2.03169e-07, 1.03343e-08, 0.0),
    7: (0.0, 2.45164e-05, 8.64192e-07, -1.53374e-08, 1.47264e-10),
    10: (0.0, -3.5996e-05, 3.17274e-07, -2.99308e-09, 1.05573e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-69.265, 1.5, 1.801),  # 1
        (108.973, 2.8, 1.60311),
        (-43.268, 6.49, None),
        (38.453, 4.0, 1.55963),
        (-9.0, 1.5, 1.83481),  # 5
        (-14.802, d6, None),
        (-105.868, 3.15, 1.58547),
        (-26.948, 4.69, None),
        (-10.612, 1.5, 1.7725),
        (1012.067, d10, None),  # 10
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
