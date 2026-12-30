"""Zoom lens, 8 elements, 28.929 to 120.775 mm, f/4.96 to 15.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (13.02, 6.746473),
    2: (4.85, 36.448671),
    3: (0.89, 96.532083),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.000110273, 6.98781e-07, 3.49557e-09, -1.03744e-10),
    11: (-69.746, -6.60592e-05, 8.24293e-07, 4.54726e-09, 4.1401e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-19.376, 2.73, 1.788),  # 1
        (194.662, 0.2, None),
        (27.589, 2.1, 1.68893),
        (1000.0, 0.99, None),
        (-57.736, 1.2, 1.8061),  # 5
        (22.625, 3.97, 1.497),
        (-19.36, 0.2, None),
        (25.498, 3.61, 1.48749),
        (-15.614, 1.0, None),
        (0.0, d10, None),  # 10
        (-50.559, 2.0, 1.58423),
        (-38.11, 0.2, None),
        (-85.065, 2.3, 1.57501),
        (-38.068, 4.37, None),
        (-10.5, 1.6, 1.741),  # 15
        (-89.626, d16, None),  # 16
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
