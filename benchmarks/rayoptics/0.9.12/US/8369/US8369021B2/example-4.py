"""Zoom lens, 9 elements, 5.1 to 14.65 mm, f/3.74 to 5.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (10.90199, 2.75644, 4.00009),
    2: (4.67628, 6.47321, 4.000252),
    3: (1.01321, 12.75508, 4.000721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5486, 0.00044029, 3.1891e-05, -9.0692e-07, 7.1345e-08),
    9: (-1.8519, 0.00033705, -4.9252e-06, 5.6338e-06, -6.2792e-07),
    15: (0.2569, 0.0012343, -8.9317e-05, 4.9433e-05, -5.6502e-06),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (11.0022, 0.8, 1.85135),  # 1
        (4.0283, 3.4, None),
        (-45.7285, 0.8, 1.618),
        (20.6681, 0.5, None),
        (9.926, 1.2, 1.84666),  # 5
        (22.9745, d6, None),
        (6.5277, 1.5, 1.49782),
        (-19.6947, 0.8, 1.8061),
        (-20.5648, 1.547, None),
        (0.0, 0.5, None),  # 10
        (16.3915, 2.5792, 1.603),
        (-5.4283, 0.5892, 1.84666),
        (-9.9873, 0.6159, None),
        (2365.688, 0.3437, 1.6968),
        (8.5478, d15, None),  # 15
        (-37.3779, 0.63, 1.48749),
        (-31.0641, 1.0, None),
        (0.0, 0.5, 1.5168),
        (0.0, d19, None),  # 19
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
