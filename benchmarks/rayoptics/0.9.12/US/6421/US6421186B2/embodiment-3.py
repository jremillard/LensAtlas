"""Zoom lens, 7 elements, 39 to 135 mm, f/5.3 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (3.22, 13.01, 8.71778),
    2: (3.0, 6.17, 33.1854),
    3: (2.72, 2.04, 84.052955),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.451e-05, -5.42e-07, 0.0),
    4: (0.0, 2.998e-05, -5.386e-07, 0.0),
    11: (0.0, 7.348e-05, 1.225e-07, 3.939e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (20.889, 2.3, 1.48089),  # 1
        (184.972, 1.18, None),
        (-17.73, 1.5, 1.84666),
        (-70.882, d4, None),
        (-197.826, 2.62, 1.4803),  # 5
        (-15.553, 0.7, None),
        (111.299, 3.26, 1.50101),
        (-10.429, 1.1, 1.804),
        (-18.074, 1.0, None),
        (0.0, d10, None),  # 10
        (-51.096, 2.53, 1.58547),
        (-26.692, 4.41, None),
        (-10.34, 1.4, 1.69),
        (-83.401, d14, None),  # 14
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
