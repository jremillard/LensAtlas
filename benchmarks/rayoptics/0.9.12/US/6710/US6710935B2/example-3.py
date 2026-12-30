"""Zoom lens, 8 elements, 38.999 to 116.06 mm, f/5.86 to 12.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d15
    1: (2.81, 11.53, 9.011619),
    2: (5.28, 6.68, 26.161224),
    3: (12.41, 1.72, 50.274516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -2.65473e-05, -7.74791e-06, 1.54979e-06, -9.43699e-08, 2.48942e-09),
    10: (0.0, 0.000136199, -4.33299e-06, 1.19885e-06, -7.70464e-08, 2.11848e-09),
    12: (0.0, 6.9181e-05, -1.15107e-06, 1.55775e-07, -3.20323e-09, 2.52034e-11),
    13: (0.0, -5.70368e-05, -1.62907e-06, 7.6639e-08, -1.182e-09, 8.00923e-12),
}  # fmt: skip


def rows(d3, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (25.227, 3.4, 1.497),  # 1
        (-47.795, 1.0, 1.84666),
        (-80.596, d3, None),
        (-13.656, 1.0, 1.801),
        (20.703, 0.2, None),  # 5
        (13.538, 3.91, 1.59551),
        (-6.863, 1.0, 1.788),
        (-28.708, 0.2, None),
        (119.619, 2.35, 1.58313),
        (-10.036, 0.8, None),  # 10
        (0.0, d11, None),
        (-136.118, 2.5, 1.58423),
        (-129.956, 5.26, None),
        (-8.5, 1.5, 1.7725),
        (-25.666, d15, None),  # 15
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
