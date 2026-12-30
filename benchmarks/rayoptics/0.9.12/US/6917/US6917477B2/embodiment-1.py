"""Fast two-group zoom lens for day and night cameras, 2.79-13.17 mm, f/1.37, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.14  # no value depends on it

POSITIONS = {  # d8, d17
    1: (34.58, 4.3),
    2: (3.61, 17.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.29736, 3.6802e-05, 1.064e-06, 2.3457e-08, -8.057e-10),
    10: (0.6984, 0.00030163, 7.0767e-08, 4.058e-08, -1.2889e-09),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (23.04, 1.0, 1.7725),  # 1
        (9.26, 2.37, None),
        (13.94, 0.9, 1.755),
        (8.0, 4.78, None),
        (-25.39, 0.9, 1.71299),  # 5
        (20.12, 0.59, None),
        (17.25, 2.64, 1.84665),
        (1107.4, d8, None),
        (9.87, 3.76, 1.56867),
        (-27.77, 0.1, None),  # 10
        (19.11, 0.8, 1.80609),
        (7.42, 5.12, 1.497),
        (-12.13, 0.1, None),
        (11.21, 1.1, 1.80517),
        (6.63, 2.0, None),  # 15
        (0.0, 4.0, 1.5168),
        (0.0, d17, None),  # 17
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
