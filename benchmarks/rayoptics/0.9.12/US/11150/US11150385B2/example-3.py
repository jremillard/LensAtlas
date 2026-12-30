"""Telephoto lens, 13 elements, 102.618 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 9.463e-07, 3.76e-10, -7.363e-13, 1.038e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (198.2969, 7.671, 1.59349),  # 1
    (-268.6761, 0.1, None),
    (91.7017, 13.288, 1.49782),
    (-128.8392, 3.5, 1.64769),
    (203.5546, 0.1, None),  # 5
    (79.7981, 8.164, 1.49782),
    (1937.332, 7.857, None),
    (-194.7154, 2.5, 1.71999),
    (117.6763, 3.032, None),
    (-1433.3956, 5.2, 1.80809),  # 10
    (-76.3175, 2.5, 1.51742),
    (53.7555, 14.437, None),
    (49.941, 11.096, 1.88462),
    (-83.5165, 1.8, 1.63199),
    (37.7378, 7.5, None),  # 15
    (0.0, 7.6, None),
    (-40.8128, 1.8, 1.69044),
    (99.5465, 8.5, 1.72916),
    (-55.0436, 0.1, None),
    (285.1075, 1.8, 1.5539),  # 20
    (41.9042, 8.5, 1.80733),
    (-158.9983, 47.773461, None),  # 22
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
