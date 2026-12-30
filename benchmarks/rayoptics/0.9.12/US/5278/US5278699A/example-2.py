"""Zoom lens, 8 elements, 36.1 to 68 mm, f/4.4 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (7.93, 9.219706),
    2: (4.97, 20.695174),
    3: (2.93, 35.599623),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.00010627284, 2.0889839e-06, -7.8624126e-08, 1.9229557e-09),
    10: (0.0, 5.7738292e-05, 1.2299472e-06, -7.9635417e-09, 0.0),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (16.532, 1.85, 1.53172),  # 1
        (32.843, 1.28, None),
        (-18.916, 1.39, 1.73077),
        (-74.92, 1.79, None),
        (-66.046, 2.03, 1.48749),  # 5
        (-15.222, 0.1, None),
        (-317.259, 2.78, 1.51633),
        (-10.337, 1.48, 1.84666),
        (-12.937, d9, None),
        (-33.749, 2.65, 1.58547),  # 10
        (-15.581, 2.59, None),
        (-11.092, 1.33, 1.72),
        (-38.299, 3.21, None),
        (-10.954, 1.42, 1.6779),
        (-23.249, d15, None),  # 15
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
