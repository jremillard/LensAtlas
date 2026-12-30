"""Projection lens for a television tube, 77.973 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.419e-07, -6.711e-11, 4.795e-14, -4.185e-17),
    4: (-1.0, -1.526e-07, 2.051e-12, 8.352e-14, -3.699e-17),
    8: (0.01, 9.403e-07, 6.194e-10, -2.664e-13, 1.667e-16),
    9: (0.01, -3.065e-06, 6.091e-09, -6.773e-12, 3.125e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (83.111, 8.0, 1.492),  # 1
    (128.317, 31.413, None),
    (-56.939, 7.0, 1.492),
    (-71.776, 0.5, None),
    (53.181, 21.0, 1.517),  # 5
    (1904.008, 8.25, None),
    (123.907, 9.0, 1.492),
    (-163.606, 36.926, None),
    (-34.78, 2.0, 1.492),
    (0.0, 7.147887, None),  # 10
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
