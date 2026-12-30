"""Zoom lens, 11 elements, 30.8 to 78.5 mm, f/4.1 to 10.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19
    1: (12.8119, 4.083623),
    2: (6.1311, 22.255488),
    3: (2.2401, 49.233708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -8.158e-06, 1.488e-07, -1.631e-09, 5.443e-13),
}  # fmt: skip


def rows(d12, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (20.505, 3.0, 1.51454),  # 1
        (46.724, 2.1, None),
        (-23.63, 1.6, 1.80411),
        (218.298, 2.0, None),
        (-98.99, 1.1, 1.78797),  # 5
        (10.13, 4.1, 1.65844),
        (-31.025, 0.2, None),
        (20.414, 4.0, 1.51454),
        (-10.751, 1.1, 1.79504),
        (-16.341, 1.94, None),  # 10
        (0.0, 1.2, 1.6727),
        (-92.799, d12, None),
        (-22.417, 3.3, 1.79668),
        (-13.251, 2.5, None),
        (-11.169, 1.5, 1.84042),  # 15
        (-25.812, 0.03, 1.49712),
        (-28.8, 2.5, None),
        (-16.898, 1.3, 1.64),
        (-65.76, d19, None),  # 19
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
