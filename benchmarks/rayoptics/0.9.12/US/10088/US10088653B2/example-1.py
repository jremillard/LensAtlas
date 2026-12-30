"""Wide-angle lens, 5 elements, 3 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.2326, 0.13767, 0.61768, -6.7302, 42.966, -142.95, 243.2, -166.78),
    2: (-0.2885, 0.039916, 0.040865, 0.10276, -3.7643, 14.487, -19.841, -8.1047),
    3: (11.1977, -0.21066, 0.18464, -6.809, 40.095, -123.53, 153.2, -59.402),
    4: (-9.8211, -0.35616, -0.87125, 11.01, -67.363, 205.7, -330.11, 221.66),
    5: (-0.9701, -0.45928, 2.6336, -15.783, 69.255, -183.69, 250.64, -132.14),
    6: (-3.9826, -0.31652, 0.91303, -2.8497, 8.3432, -14.93, 13.922, -5.0613),
    7: (-48.9908, 0.043589, -0.98024, 2.8448, -5.8608, 7.3961, -5.1553, 1.4866),
    8: (-4.5555, 0.048934, -0.28889, 0.18786, 0.068892, -0.12908, 0.05789, -0.0095115),
    9: (-83.6932, -0.68389, -0.56041, -0.23689, 0.061996, -0.010263, 0.00099932, -4.3995e-05),
    10: (-6.5551, -0.33112, 0.2756, -0.1445, 0.047221, -0.0095605, 0.0010903, -5.2675e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0867, 0.4159, 1.5),  # 1
    (3.0165, 0.2601, None),
    (-7.4795, 0.3087, 1.54),
    (-2.3886, 0.1547, None),
    (-1.1136, 0.2236, 1.64),  # 5
    (-1.6554, 0.2162, None),
    (-7.0527, 0.5164, 1.54),
    (-1.3924, 0.3545, None),
    (1.8335, 0.2445, 1.54),
    (0.6528, 0.2465, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.4363, None),  # 12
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
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
