"""Zoom lens of a digital camera with a field lens and a cover plate, f = 6.48 to 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (14.7161, 14.4079, 1.036),
    2: (4.5903, 20.1265, 1.0687),
    3: (0.1946, 27.0647, 1.0707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000688, 2.6056e-05, -2.354e-06, 6.1824e-08),
    4: (0.0, 0.000418, 5.7715e-05, -5.2267e-06, 1.1921e-07),
    5: (0.0, 0.001894, 6.2928e-05, -5.7992e-06, 1.4496e-07),
    6: (0.0, 0.000768, 1.3743e-06, -1.8943e-06, 2.1847e-08),
    10: (0.0, -0.001532, 9.3532e-06, -8.0189e-07, 8.3468e-08),
    11: (-1.0, -0.001127, -2.3637e-05, 5.1934e-07, 2.1492e-08),
    12: (0.0, -0.000926, -2.945e-05, 7.5574e-07, 1.4333e-08),
    13: (0.0, 0.000198, 2.1728e-05, -3.0731e-07, 1.4342e-08),
    14: (0.0, -0.001195, 5.0738e-05, -1.5837e-06, 0.0),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (21.428322, 0.9, 1.622861),  # 1
        (5.264807, 1.8, None),
        (25.88634, 2.3, 1.590088),
        (-13.147298, 0.9, None),
        (-5.586438, 0.9, 1.492067),  # 5
        (-21.017589, d6, None),
        (0.0, 0.507589, None),
        (8.797807, 1.685317, 1.518721),
        (0.0, 2.806641, None),
        (-11.48177, 0.8, 1.590088),  # 10
        (9.519598, 0.2949, None),
        (7.892082, 2.4, 1.492067),
        (-6.194107, d13, None),
        (47.852306, 1.0, 1.590088),
        (0.0, 0.0, None),  # 15
        (0.0, 0.55, 1.524582),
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
