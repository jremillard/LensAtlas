"""Zoom lens for a digital camera, 4-11.57 mm, embodiment 2, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (13.041, 3.81, 1.691, 0.999683),
    2: (4.402, 7.631, 1.873, 0.999683),
    3: (1.522, 11.994, 1.682, 0.999683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00273617, -0.000126193, 2.39511e-06, -4.22503e-10),
    2: (-0.279487, 0.00226345, 1.84699e-05, -1.59298e-05, 6.42625e-07),
    6: (-2.1111, 0.00123815, -0.000304806, 9.3542e-06, -6.86632e-06),
    7: (5.15134, 0.000808235, -0.000220064, -2.92824e-05, 2.51232e-07),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-16.3, 1.0, 1.8061),  # 1
        (5.065, 1.09, None),
        (7.452, 1.85, 1.8052),
        (74.484, d4, None),
        (0.0, 0.5, None),  # 5
        (3.985, 1.97, 1.6935),
        (-9.388, 0.1, None),
        (7.333, 0.5, 1.8467),
        (2.8, d9, None),
        (17.311, 1.36, 1.5168),  # 10
        (-17.526, d11, None),
        (0.0, 2.0, 1.5168),
        (0.0, d13, None),  # 13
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
