"""Zoom lens, 12 elements, 20.6 to 34 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d22
    1: (16.008, 7.196, 36.898997),
    2: (1.2, 1.4, 53.662914),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.829e-06, -2.078e-08, -4.786e-11),
}  # fmt: skip


def rows(d7, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (50.915, 1.5, 1.7859),  # 1
        (18.677, 7.201, None),
        (95.348, 1.5, 1.804),
        (22.551, 0.28, 1.53256),
        (18.0, 8.314, None),  # 5
        (37.544, 3.52, 1.84666),
        (127.898, d7, None),
        (53.582, 4.468, 1.51742),
        (-21.269, 1.5, 1.804),
        (-63.353, d10, None),  # 10
        (0.0, 1.288, None),
        (321.162, 2.877, 1.60285),
        (-29.502, 0.861, None),
        (24.96, 4.828, 1.48749),
        (-23.877, 1.5, 1.834),  # 15
        (90.211, 10.07, None),
        (63.256, 1.5, 1.84666),
        (25.491, 1.671, None),
        (-81.972, 2.558, 1.58913),
        (-25.305, 0.1, None),  # 20
        (-94.077, 2.187, 1.58913),
        (-39.658, d22, None),  # 22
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
