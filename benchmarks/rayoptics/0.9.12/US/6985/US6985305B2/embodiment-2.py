"""Zoom lens, 5 elements, 3.35 to 6.43 mm, f/2.89 to 3.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d6, d13, d15
    1: (7.395, 1.0, 0.998, 1.0),
    2: (3.434, 3.669, 2.289, 1.0),
    3: (1.379, 4.39, 3.624, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.1466, -0.00208254, 0.000119678, -9.54521e-06, -1.04768e-06),
    5: (30.66, -0.000679548, -0.000187722, -1.24461e-05, 3.06312e-07),
    8: (-1.92, 0.00106769, 9.84157e-05, -9.49425e-06, 8.66385e-07),
    12: (0.0, -0.0055425, 8.03485e-05, 9.77629e-06, 1.97559e-06),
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
        (5.111, 2.5, 1.50914),
        (-33.812, 0.8, None),
        (12.088, 1.5, 1.58385),  # 10
        (5.889, 0.9, None),
        (14.723, 1.5, 1.50914),
        (8.256, d13, None),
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
