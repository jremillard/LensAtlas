"""Wide-angle lens, 6 elements, 0.73 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.037  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.3257, -0.11127, -0.027183, -0.031997176, -0.047108, 0.039866),
    3: (0.0, -0.1574, 0.024791, 0.054032, -0.073181, -8.61889e-05),
    4: (-0.0992, 0.45629, -0.52977, 0.37768, 1.5592, -5.74482e-06),
    5: (-0.1869, 0.14911, -0.42125, 1.0204, 0.36913, 0.0),
    6: (-9.0667, 0.38063, 2.529, -5.8053, -0.54092, 0.0),
    8: (0.1786, -0.075592, -1.6837, 6.3882, -33.94, 0.0),
    9: (-0.4239, -0.98349, 1.9202, -7.9478, 23.636, 0.0),
    10: (-0.147, 0.1423, -4.2351, 6.8686, 28.707, 0.0),
    11: (-13.9321, -0.32943, 0.28553, -0.37439, 2.2575, 0.0),
    12: (-8.3025, 0.10809, -0.51206, 0.22963, -0.15614, 5.41045e-05),
    13: (6.2475, 0.29762, -0.84046, 0.54442, -0.19382, 3.6446e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1000.0, 0.32, 1.544),  # 1
    (0.5364, 0.3633, None),
    (1.3913, 0.3, 1.544),
    (0.8886, 0.1197, None),
    (0.7869, 0.577, 1.636),  # 5
    (2.5534, 0.1397, None),
    (0.0, 0.03, None),
    (1.3271, 0.6345, 1.544),
    (-0.6207, 0.04, None),
    (-0.6681, 0.3, 1.636),  # 10
    (-2.5775, 0.03, None),
    (0.8887, 0.4858, 1.544),
    (4.9286, 0.1, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.4624, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
