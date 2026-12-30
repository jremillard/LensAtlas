"""Zoom lens of a digital camera with a field lens and a cover plate, f = 6.73 to 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (13.6456, 15.0257, 1.036),
    2: (4.4686, 20.5176, 1.1311),
    3: (0.122, 27.6764, 1.0701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000241, -2.7449e-06, 1.4345e-07, 1.468e-08),
    4: (0.0, -0.000359, -1.5485e-05, 8.8996e-07, -2.6341e-08),
    12: (0.0, -0.000739, -9.4986e-05, 9.3341e-06, -1.4616e-07),
    13: (0.0, 0.000576, -7.4944e-06, -2.5618e-06, 3.4164e-07),
    14: (0.0, -0.003952, 0.000526, -3.4852e-05, 8.4331e-07),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (23.0797, 0.9, 1.622861),  # 1
        (5.281015, 1.8, None),
        (15.070017, 2.3, 1.590088),
        (-43.686384, 0.9, None),
        (-9.701923, 0.9, 1.48914),  # 5
        (-138.786507, d6, None),
        (0.0, 0.811253, None),
        (8.584438, 1.696788, 1.518721),
        (176.4456, 2.8056, None),
        (-9.582165, 0.8, 1.704439),  # 10
        (17.478984, 0.30765, None),
        (7.684152, 2.4, 1.492067),
        (-6.297309, d13, None),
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
