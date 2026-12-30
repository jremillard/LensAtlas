"""Wide projection lens for a liquid crystal television, 21.7 mm, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 555.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.66671, 9.056717e-06, -6.141192e-09, 1.298421e-12, 7.969922e-16),
    2: (0.5, 9.701383e-06, -4.700787e-09, -1.107547e-11, 8.994763e-15),
    18: (-45.3169, -1.7912986e-05, 2.3356823e-09, 5.267746e-11, -5.079977e-14),
    19: (0.598261, 1.267814e-05, 2.0820712e-09, 2.594471e-11, -1.146374e-14),
    20: (4.485518, 3.756551e-05, -4.0091649e-08, 2.422088e-11, 3.862568e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (57.14, 4.55, 1.49291),  # 1
    (37.0, 10.143, None),
    (75.0, 3.0, 1.51827),
    (26.0, 5.7, None),
    (36.21, 3.0, 1.51827),  # 5
    (21.3, 13.3, None),
    (-325.87, 2.7, 1.51827),
    (480.0, 6.69, None),
    (46.195, 5.7, 1.81087),
    (-180.0, 3.4, None),  # 10
    (-79.108, 3.5, 1.83853),
    (-42.223, 8.711, None),
    (-30.0, 3.0, 1.85306),
    (31.07, 17.0, 1.6991),
    (-45.587, 1.4614, None),  # 15
    (52.183, 18.0, 1.62229),
    (-87.592, 12.604, None),
    (175.0, 5.7, 1.49291),
    (-39.235, 6.6893, None),
    (-70.0, 5.1, 1.49291),  # 20
    (500.0, 0.0, 1.44671),
    (0.0, 8.0, 1.44671),
    (0.0, 1.6, 1.51827),
    (0.0, 6.0, 1.44671),
    (0.0, 4.1, 1.46579),  # 25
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
