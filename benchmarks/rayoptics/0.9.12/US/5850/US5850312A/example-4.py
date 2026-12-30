"""Zoom lens, 5 elements, 36 to 76.5 mm, f/4.63 to 8.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10
    1: (4.83, 13.31, 10.478771),
    2: (5.55, 5.45, 31.730511),
    3: (3.44, 1.58, 53.926324),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.3489e-05, 6.4043e-08, 1.9443e-09, 0.0),
    3: (-1.678, -0.00017571, -1.3611e-06, -3.6953e-08, 4.5263e-10),
    8: (-15.4239, -7.8313e-05, 1.3324e-07, -1.4315e-09, 6.7894e-12),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (67.684, 2.0, 1.49241),  # 1
        (61.627, d2, None),
        (-34.829, 8.15, 1.56883),
        (-7.293, 2.38, 1.76182),
        (-10.595, 1.0, None),  # 5
        (0.0, d6, None),
        (-164.318, 2.32, 1.59551),
        (-34.286, 5.58, None),
        (-13.433, 1.8, 1.6935),
        (44509.3797, d10, None),  # 10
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
