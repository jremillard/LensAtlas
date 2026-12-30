"""Zoom lens, 6 elements, 5.04 to 23.95 mm, f/3.64 to 6.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (18.2761, 4.6801, 2.2637),
    2: (6.165, 9.8188, 2.1361),
    3: (0.61, 20.3133, 2.4348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.000190605, -4.74056e-06, 2.43496e-07, -3.13685e-09),
    4: (-1.0, -0.000402146, -3.82411e-06, 2.77395e-07, -5.62687e-09),
    5: (-3.62708, 0.00179689, -7.87258e-05, 2.63601e-06, -1.6808e-07),
    6: (-1.0, 0.000286809, -4.88853e-06, 3.46043e-07, -1.37397e-07),
    11: (-1.0, -0.00047294, -6.05292e-06, 2.8562e-06, -8.36964e-09),
    12: (-1.0, -0.000436722, -3.96137e-06, 1.69117e-06, 4.64891e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (413.40668, 0.5, 1.890397),  # 1
        (7.33036, 1.510654, None),
        (10.35433, 1.60611, 2.0988),
        (16.26243, d4, None),
        (5.51674, 1.428697, 1.58913),  # 5
        (-30.79599, 0.1, None),
        (7.50894, 1.538652, 1.836069),
        (-8.61441, 0.4, 1.671977),
        (3.26451, 0.7, None),
        (0.0, d10, None),  # 10
        (-46.5271, 1.415888, 1.5312),
        (-9.82793, d12, None),
        (0.0, 0.3, 1.516798),
        (0.0, 0.3, None),
        (0.0, 0.5, 1.516798),  # 15
        (0.0, 0.5, None),  # 16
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
