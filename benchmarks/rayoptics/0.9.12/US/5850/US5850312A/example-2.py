"""Zoom lens, 6 elements, 39.1 to 87 mm, f/4.64 to 8.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (3.11, 15.61, 9.277393),
    2: (3.16, 7.98, 29.663546),
    3: (7.51, 3.21, 57.964103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.7463e-07, 7.2872e-08, -3.6425e-10, 0.0),
    3: (6.1963, -9.9201e-05, -1.0089e-06, 5.3956e-09, -6.4608e-11),
    11: (-2.7719, -0.00020403, 8.1619e-07, -4.3485e-09, 9.5073e-12),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (129.471, 2.0, 1.49241),  # 1
        (137.49, d2, None),
        (37.749, 2.0, 1.49241),
        (36.679, 1.42, None),
        (-119.576, 9.02, 1.6727),  # 5
        (25.855, 3.83, 1.62041),
        (-15.328, 1.0, None),
        (0.0, d8, None),
        (-30.172, 4.1, 1.62004),
        (-15.345, 3.29, None),  # 10
        (-11.327, 1.8, 1.6968),
        (-142.902, d12, None),  # 12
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
