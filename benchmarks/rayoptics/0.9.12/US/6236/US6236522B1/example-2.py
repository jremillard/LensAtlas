"""Zoom lens, 5 elements, 39.14 to 87.301 mm, f/4.63 to 7.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (4.0, 17.15, 8.832858),
    2: (12.717, 8.42, 23.429843),
    3: (19.382, 1.2, 44.251861),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00043537, -7.1921e-06, -3.9969e-07, 0.0),
    8: (0.6339, 8.62e-05, 6.0057e-06, -3.1004e-07, 8.583e-09),
    9: (0.0903, 5.9736e-05, 1.2568e-06, -1.1661e-08, 5.3122e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (19.3675, 3.5, 1.72916),  # 1
        (73.3237, 1.5, 1.84666),
        (32.3602, d3, None),
        (0.0, 2.0, None),
        (-11.2363, 1.5, 1.58144),  # 5
        (-14.0144, 0.3, None),
        (-22.6853, 3.8, 1.34),
        (-7.6659, d8, None),
        (-13.3235, 1.8, 1.34),
        (84.8594, d10, None),  # 10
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
