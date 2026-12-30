"""Zoom lens, 11 elements, 39.494 to 172.699 mm, f/4.6 to 12.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d21
    1: (2.85, 15.0807, 7.99),
    2: (14.6991, 2.6175, 90.406),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-5.22698642, -7.17163390182e-05, 2.139840061343e-07, -5.317682219928e-10),
    17: (-36.42734403, -5.931983186656e-05, 4.447741348046e-07, -2.032630439287e-09),
}  # fmt: skip


def rows(d6, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-32.54, 1.0, 1.835),  # 1
        (575.357, 0.1, None),
        (69.675, 4.0, 1.48749),
        (-29.058, 0.1, None),
        (27.11, 4.03, 1.497),  # 5
        (489.293, d6, None),
        (-21.337, 1.62, 1.835),
        (12.86, 3.5, 1.72825),
        (-37.709, 1.21, None),
        (0.0, 0.5, None),  # 10
        (51.687, 6.6, 1.497),
        (-13.79, 1.04, 1.84666),
        (-27.089, 0.1, None),
        (-324.076, 2.28, 1.58913),
        (-19.458, 1.2, None),  # 15
        (0.0, d16, None),
        (-40.438, 3.17, 1.81474),
        (-14.233, 1.0, 1.497),
        (53.721, 4.7, None),
        (-13.274, 1.2, 1.8042),  # 20
        (-41.077, d21, None),  # 21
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
