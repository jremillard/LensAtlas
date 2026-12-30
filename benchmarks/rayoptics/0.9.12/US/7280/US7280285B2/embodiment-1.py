"""Projection lens, 9 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.8825237, 0.019720744, -0.0023931505, 0.0002487365, -1.2707376e-05),
    2: (0.043172, 0.014720878, -0.0021211266, 0.00010629315, -2.8746961e-06),
    10: (0.5103471, 0.022200056, -0.0037150194, 0.00034031675, 1.6482618e-05),
    11: (8.5647647, 0.067276717, 0.0046687338, -0.00022320421, -1.4655263e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.385, 0.362, 1.49018),  # 1
    (7.916, 0.317, None),
    (3.608, 0.208, 1.80518),
    (1.905, 0.966, None),
    (-23.462, 0.176, 1.51633),  # 5
    (2.5, 4.144, None),
    (0.0, 0.679, None),
    (3.061, 0.36, 1.84666),
    (19.069, 1.63, None),
    (-5.337, 0.136, 1.49018),  # 10
    (-4.774, 0.091, None),
    (-14.121, 0.411, 1.51633),
    (-2.114, 0.091, 1.7847),
    (2.71, 0.752, 1.497),
    (-2.652, 0.018, None),  # 15
    (4.887, 0.798, 1.497),
    (-2.798, 0.78, None),
    (0.0, 3.122, 1.51633),
    (0.0, 0.014, None),  # 19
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
