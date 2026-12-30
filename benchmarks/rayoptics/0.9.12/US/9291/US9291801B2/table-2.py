"""Wide-angle lens, 5 elements, 3.37 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.003257, -0.0001093),
    2: (0.0, 0.00364, 0.0003788),
    3: (0.0, 0.03108, -0.002436),
    4: (0.0, -0.001158, -0.004964),
    5: (0.0, 0.02471, 0.0001187),
    6: (0.0, 0.03732, -0.004911),
    8: (0.0, -0.02744, 0.01062),
    9: (0.0, -0.09543, 0.05957),
    10: (0.0, -0.01093, 0.01315),
    11: (0.0, 0.06936, -0.0213),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.888, 0.648, 1.535),  # 1
    (-1042.209, 1.877, None),
    (15.994, 0.6, 1.535),
    (1.995, 1.682, None),
    (-5.093, 0.69, 1.535),  # 5
    (-2.844, 1.544, None),
    (0.0, 0.544, None),
    (2.2, 1.434, 1.535),
    (-1.585, 0.1, None),
    (-1.454, 0.346, 1.614),  # 10
    (-2.775, 0.7, None),
    (0.0, 0.7, 1.517),
    (0.0, 0.556, None),  # 13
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
