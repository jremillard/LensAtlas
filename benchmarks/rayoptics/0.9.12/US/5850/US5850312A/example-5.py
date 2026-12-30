"""Zoom lens, 6 elements, 36.2 to 76.4 mm, f/4.7 to 8.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d13
    1: (3.53, 12.39, 8.971945),
    2: (2.93, 5.77, 28.371168),
    3: (2.22, 2.29, 49.870893),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.5313, -9.2894e-05, -7.0841e-07, -7.3431e-10, -2.2903e-11),
}  # fmt: skip


def rows(d2, d7, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (21.608, 2.0, 1.49241),  # 1
        (21.259, d2, None),
        (1007.218, 4.96, 1.69895),
        (20.203, 1.07, None),
        (25.595, 5.23, 1.67),  # 5
        (-15.361, 1.0, None),
        (0.0, d7, None),
        (-37.603, 2.88, 1.62004),
        (-16.955, 0.11, None),
        (-28.166, 1.2, 1.7725),  # 10
        (-56.918, 3.75, None),
        (-14.617, 1.8, 1.6968),
        (-215.542, d13, None),  # 13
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
