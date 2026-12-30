"""Projection lens, 8 elements, 7.6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (-1.0, 7.2078e-05, 0.0023139, -0.0010333, 0.00016107, 5.5693e-06, -1.1862e-06, 1.5435e-06, 2.6429e-07, -1.878e-07, -9.9748e-08, 2.7997e-09, 1.4969e-08, -2.2535e-09),
    4: (-1.0, -0.0013696, 0.0039854, -0.0017348, -0.0002676, 0.00027567, 4.4089e-05, -2.2054e-05, -9.7358e-06, 6.5086e-07, 1.0996e-06, 6.8375e-08, -9.6556e-08, 1.0113e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.229, 0.8, 1.74),  # 1
    (4.45, 1.46, None),
    (7.8, 2.0, 1.491),
    (6.619, 1.57, None),
    (14.081, 5.5, 1.7847),  # 5
    (-12.532, 2.15, None),
    (0.0, 2.67, None),
    (-17.214, 0.8, 1.8061),
    (13.525, 2.0, None),
    (40.568, 3.0, 1.7292),  # 10
    (-9.52, 1.35, None),
    (27.766, 0.8, 1.8467),
    (9.839, 3.0, 1.497),
    (-25.445, 0.1, None),
    (14.426, 2.0, 1.4875),  # 15
    (301.906, 3.4, None),
    (0.0, 11.5, 1.9037),
    (0.0, 2.1, 1.5163),
    (0.0, 0.00373601, None),  # 19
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
