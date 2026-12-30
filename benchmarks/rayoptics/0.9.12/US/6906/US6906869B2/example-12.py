"""Zoom lens, 8 elements, 29.039 to 120.845 mm, f/4.96 to 15.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (13.28, 6.774464),
    2: (5.0, 36.655384),
    3: (0.99, 96.934232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-6.966, 0.000140718, 6.67089e-07, 1.02577e-08, -1.44753e-10),
    11: (-60.073, -4.22058e-05, 1.39433e-06, -1.11409e-08, 7.73288e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-19.859, 1.6, 1.804),  # 1
        (312.909, 0.2, None),
        (32.995, 2.0, 1.58423),
        (74.21, 0.99, None),
        (-92.564, 1.2, 1.804),  # 5
        (33.249, 3.75, 1.48749),
        (-18.216, 0.2, None),
        (25.563, 5.08, 1.497),
        (-15.464, 1.0, None),
        (0.0, d10, None),  # 10
        (-41.395, 2.0, 1.58423),
        (-35.088, 0.2, None),
        (-136.686, 2.3, 1.54072),
        (-37.701, 4.29, None),
        (-10.5, 1.6, 1.741),  # 15
        (-95.688, d16, None),  # 16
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
