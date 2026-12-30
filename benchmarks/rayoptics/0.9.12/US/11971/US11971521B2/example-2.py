"""Miniature camera lens, 4 elements, 1.73 mm, f/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.087  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-18.0958, 0.088973, 3.3823, -42.023, 222.48, -629.82, 916.99, -465.14, -310.24, 333.5),
    3: (-19.4214, 1.0816, -15.076, 109.88, -543.61, 1740.0, -3547.5, 4452.9, -3140.5, 953.51),
    4: (-18.8167, 1.0271, -5.403, 13.83, -7.2276, -121.49, 471.87, -780.04, 613.25, -184.87),
    5: (-13.0704, 0.32622, -1.7941, 12.224, -63.513, 177.15, -284.1, 264.77, -133.68, 28.423),
    6: (-15.2799, 0.047392, -1.5238, 9.2779, -31.326, 58.191, -56.641, 23.441, 1.8559, -3.2566),
    7: (39.0814, -3.2521, 17.751, -70.297, 194.71, -368.44, 463.51, -368.04, 166.44, -32.571),
    8: (-6.4917, 0.45335, -1.8604, 2.349, 2.6889, -14.724, 23.481, -19.072, 7.9482, -1.3461),
    9: (-1.4574, 0.025559, -1.9441, 5.9218, -10.039, 10.418, -6.6941, 2.5688, -0.53178, 0.044758),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.0787, None),  # 1
    (1.4467, 0.256, 1.53),
    (1.1704, 0.1109, None),
    (1.172, 0.3919, 1.63),
    (4.7221, 0.2402, None),  # 5
    (-1.633, 0.497, 1.53),
    (-7.6934, 0.0808, None),
    (0.5484, 0.3293, 1.63),
    (0.8389, 0.3734, None),
    (0.0, 0.25, 1.51),  # 10
    (0.0, 0.4706, None),  # 11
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
