"""Wide-angle lens, 6 elements, 1.8 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (8.7709, 0.0067233, 0.0025316, -0.0011662, 0.0001827, -1.0317e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-0.72114, 0.044491, 0.030691, -0.025914, 0.05095, -0.028205, 0.0, 0.0, 0.0, 0.0),
    3: (-17.831, -0.12566, 0.072982, -0.69231, 3.0223, -8.6241, 15.768, -17.329, 10.431, -2.643),
    4: (27.576, -0.11661, 0.52786, -6.884, 59.492, -294.55, 883.4, -1578.5, 1545.8, -637.05),
    6: (-29.943, 0.019147, -0.65776, 5.3554, -28.558, 98.636, -216.6, 291.09, -218.49, 70.605),
    7: (1.4566, -0.01554, -0.46693, -1.5213, 16.31, -59.195, 119.98, -142.85, 93.406, -25.957),
    8: (-122.66, 0.29088, -2.2079, 6.2204, -12.78, 16.544, -8.4771, -7.3329, 12.671, -5.1699),
    9: (-11.962, 0.042993, 0.16106, -1.7868, 5.6054, -10.117, 11.652, -8.4537, 3.5186, -0.63956),
    10: (-9.659, -0.22149, 0.69639, -1.3811, 1.9375, -1.9008, 1.2749, -0.55166, 0.13751, -0.014904),
    11: (-0.17261, -0.032342, 0.041911, -0.1961, 0.48337, -0.66785, 0.5626, -0.28734, 0.082425, -0.010133),
    12: (-31.932, -0.28785, 0.28323, -0.41828, 0.48436, -0.35692, 0.15341, -0.034015, 0.0027958, 5.6777e-05),
    13: (-19.993, -0.08882, 0.062229, -0.055151, 0.040676, -0.020298, 0.0064389, -0.0012465, 0.00013465, -6.2406e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.524, 0.503, 1.81),  # 1
    (1.417, 0.908, None),
    (49.806, 0.971, 1.64),
    (-5.798, 0.031, None),
    (0.0, 0.068, None),  # 5
    (3.933, 0.72, 1.54),
    (-1.977, 0.085, None),
    (3.106, 0.333, 1.68),
    (1.432, 0.105, None),
    (2.001, 1.295, 1.54),  # 10
    (-2.147, 0.623, None),
    (-3.025, 0.45, 1.66),
    (3.557, 0.193, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.4, None),  # 15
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
