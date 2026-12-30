"""Miniature camera lens, 6 elements, 5.494 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.822, 0.0052185, 0.049567, -0.12612, 0.19316, -0.18031, 0.10451, -0.036995, 0.0073845, -0.00065144),
    2: (0.0, -0.057012, 0.13977, -0.33758, 0.57373, -0.63228, 0.44247, -0.19033, 0.0459, -0.0047573),
    3: (0.0, -0.061174, 0.14015, -0.24061, 0.41675, -0.52458, 0.43123, -0.21893, 0.062429, -0.0076662),
    4: (0.0, -0.027276, 0.13517, -0.30227, 0.66627, -0.9641, 0.87811, -0.48381, 0.14868, -0.019445),
    5: (0.0, -0.065169, 0.10895, -0.30637, 0.59057, -0.73677, 0.59313, -0.28982, 0.075183, -0.0070737),
    6: (0.0, -0.088815, 0.19974, -0.50503, 0.83564, -0.88185, 0.59405, -0.24589, 0.056763, -0.005572),
    7: (0.0, -0.090595, 0.13171, -0.25023, 0.29968, -0.22407, 0.10694, -0.031534, 0.0052103, -0.00036819),
    8: (0.0, -0.045831, -0.019011, 0.043671, -0.045663, 0.029997, -0.01151, 0.0025145, -0.00029168, 1.3978e-05),
    9: (0.0, -0.020593, 0.00081115, 0.00013331, -0.0021718, 0.0024559, -0.0010466, 0.00022065, -2.3397e-05, 1.0013e-06),
    10: (0.0, 0.019069, -0.0099616, 0.0031825, 5.3471e-06, -0.00043727, 0.00016416, -2.7428e-05, 2.2063e-06, -6.9144e-08),
    11: (-1.0, -0.066739, 0.018022, -0.006448, 0.0035657, -0.0014043, 0.00031061, -3.744e-05, 2.316e-06, -5.779e-08),
    12: (-10.723, -0.035535, 0.0092884, -0.0018444, 0.00027445, -3.2212e-05, 2.8077e-06, -1.6387e-07, 5.6071e-09, -8.4231e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.968, 0.85, 1.5444),  # 1
    (8.743, 0.124, None),
    (10.456, 0.25, 1.67),
    (4.317, 0.357, None),
    (47.557, 0.4, 1.5661),  # 5
    (25.86, 0.355, None),
    (8.802, 0.4, 1.5844),
    (12.321, 0.345, None),
    (27.231, 1.262, 1.5444),
    (-3.175, 0.538, None),  # 10
    (-5.177, 0.6, 1.5346),
    (2.873, 0.46, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.346, None),  # 14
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
