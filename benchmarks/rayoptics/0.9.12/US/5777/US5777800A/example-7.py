"""Zoom lens, 5 elements, 39.2 to 130.8 mm, f/5.6 to 10.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (20.0, 7.445993),
    2: (9.97, 36.096322),
    3: (4.3, 90.13672),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.227565, -0.000126466, -2.36079e-06, 1.98548e-09, 0.0, 0.0),
    4: (0.612064, -4.81361e-05, -2.2637e-06, 1.46456e-08, 0.0, 0.0),
    7: (68.1003, 3.58861e-05, -6.83295e-08, 1.69893e-08, -2.48942e-10, 1.18656e-12),
    8: (0.262657, -3.4592e-05, -6.23553e-08, 2.17873e-10, 4.20139e-13, -3.31265e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.84666),  # 1
        (78.15, 1.2, None),
        (21.126, 2.0, 1.583),
        (20.389, 3.68, None),
        (344.712, 6.0, 1.51633),  # 5
        (-13.266, d6, None),
        (-85.276, 4.5, 1.497),
        (-21.488, 3.51, None),
        (-11.432, 1.5, 1.713),
        (-110.923, d10, None),  # 10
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
