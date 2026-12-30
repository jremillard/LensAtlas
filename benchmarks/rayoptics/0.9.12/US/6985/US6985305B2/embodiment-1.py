"""Zoom lens, 5 elements, 3.35 to 6.43 mm, f/2.89 to 3.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d6, d13, d15
    1: (7.395, 1.0, 0.885, 1.0),
    2: (3.367, 3.713, 2.2, 1.0),
    3: (1.264, 4.45, 3.567, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0278, -0.00158156, 0.000120459, -5.29088e-06, -1.0851e-06),
    5: (13.15, 9.51305e-05, 4.85233e-05, -2.82705e-05, -1.49929e-06),
    8: (-1.0, 0.00058188, 7.72949e-05, -2.91369e-06, 6.16356e-07),
    12: (0.0, -0.00606802, -6.72632e-06, 1.08011e-05, -2.05541e-06),
}  # fmt: skip


def rows(d4, d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-105.256, 1.25, 1.50914),  # 1
        (3.725, 1.7, None),
        (0.0, 4.8, 1.58385),
        (0.0, d4, None),
        (14.566, 1.8, 1.50914),  # 5
        (-13.487, d6, None),
        (0.0, 0.0, None),
        (4.291, 2.5, 1.50914),
        (-27.904, 0.8, None),
        (-50.0, 1.5, 1.58385),  # 10
        (6.916, 0.9, None),
        (12.944, 1.5, 1.50914),
        (14.26, d13, None),
        (0.0, 1.2, 1.5168),
        (0.0, d15, None),  # 15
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
