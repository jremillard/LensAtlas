"""Zoom lens, 11 elements, 39.127 to 87.01 mm, f/2.9 to 5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (4.5881, 15.2116, 7.828),
    2: (18.2995, 1.0059, 52.292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.18102275, 5.124086557e-05, 7.66142725e-08, 1.933346358e-09, -6.058939912e-12),
}  # fmt: skip


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-27.4, 1.81, 1.84666),  # 1
        (-41.385, 0.1, None),
        (-721.8, 2.09, 1.56907),
        (-32.703, d4, None),
        (-34.608, 0.8, 1.62299),  # 5
        (10.157, 4.8, 1.81474),
        (100.0, 1.81, None),
        (-32.74, 4.0, 1.6727),
        (-82.622, 0.15, None),
        (275.667, 3.11, 1.583313),  # 10
        (-27.255, 0.12, None),
        (-519.1, 4.71, 1.56907),
        (-12.466, 1.08, 1.84666),
        (-20.142, d14, None),
        (-1850.0, 2.64, 1.84666),  # 15
        (-45.11, 0.25, None),
        (-180.784, 1.2, 1.8042),
        (43.88, 7.44, None),
        (-19.567, 1.2, 1.8042),
        (-51.071, d20, None),  # 20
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
