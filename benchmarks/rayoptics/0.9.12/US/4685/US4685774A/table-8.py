"""Projection lens for a television tube, 73.46 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.367e-07, -7.618e-10, 1.948e-13, -9.533e-18, -1.828e-19, -1.243e-22),
    2: (0.0, 8.323e-07, 1.028e-10, 2.659e-13, 2.195e-16, -1.797e-19, -7.675e-24),
    3: (-1.0, -5.358e-07, 2.188e-10, 6.487e-14, -1.189e-17, -8.486e-21, 1.435e-23),
    4: (-1.0, -5.07e-07, -7.779e-11, -1.567e-13, 4.046e-19, 4.275e-20, 4.21e-24),
    5: (0.01, -6.246e-06, 6.94e-09, -9.249e-12, 4.418e-15, -1.729e-19, -4.298e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.476, 9.0, 1.491),  # 1
    (117.72, 16.64, None),
    (95.471, 26.0, 1.491),
    (-61.646, 35.75, None),
    (-40.48, 2.0, 1.586),  # 5
    (-45.194, 8.2, 1.46),
    (0.0, 15.5, 1.526),
    (-600.001, 0.0, None),  # 8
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
