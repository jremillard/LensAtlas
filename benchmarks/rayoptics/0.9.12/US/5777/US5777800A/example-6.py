"""Zoom lens, 5 elements, 39.3 to 130.8 mm, f/4.5 to 10.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (20.0, 7.410547),
    2: (9.97, 35.984243),
    3: (4.3, 89.876046),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.400167, -0.000122951, -2.2575e-06, 3.06558e-09, 0.0, 0.0),
    4: (-0.0329757, -4.28967e-05, -2.26073e-06, 1.53807e-08, 0.0, 0.0),
    7: (72.5, 4.23788e-05, -2.59511e-07, 1.48436e-08, -1.96759e-10, 8.66872e-13),
    8: (0.640464, -2.26078e-05, -1.26874e-07, -1.29819e-09, 2.18638e-11, -4.30313e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.84666),  # 1
        (79.072, 1.2, None),
        (21.126, 2.0, 1.583),
        (20.389, 3.87, None),
        (188.582, 6.0, 1.51633),  # 5
        (-13.697, d6, None),
        (-88.106, 4.5, 1.497),
        (-21.508, 3.45, None),
        (-11.562, 1.5, 1.713),
        (-128.347, d10, None),  # 10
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
