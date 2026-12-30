"""Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.21 to 5.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (20.94442, 13.7311, 0.499899),
    2: (8.43913, 21.40412, 0.499898),
    3: (0.9928, 34.46456, 0.499979),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6062, 3.4731e-05, 5.7359e-07, -4.0968e-09, 3.5914e-11),
    15: (-75.9205, -0.0001527, 7.9423e-06, -1.1109e-07, 5.5659e-10),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (36.439, 1.0, 1.76802),  # 1
        (8.118, 5.99, None),
        (100.0, 1.0, 1.603),
        (26.8669, 1.3691, None),
        (17.5015, 2.0628, 1.84666),  # 5
        (34.8099, d6, None),
        (16.4422, 1.6, 1.497),
        (-155.682, 1.0, None),
        (0.0, 1.0, None),
        (13.4155, 2.5, 1.757),  # 10
        (-32.3998, 2.3647, 1.90366),
        (18.3396, 4.2568, None),
        (28.2532, 4.5, 1.54771),
        (-10.4654, 1.0, 1.883),
        (-33.0184, d15, None),  # 15
        (0.0, 3.54, 1.5168),
        (0.0, d17, None),  # 17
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
