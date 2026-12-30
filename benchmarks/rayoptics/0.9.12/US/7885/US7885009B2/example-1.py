"""Projection lens, 4 elements, 10.6 mm, f/3.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00010511, -2.0677e-06, 8.9228e-08, 6.6687e-10),
    10: (0.0, 2.4747e-06, -2.0036e-06, 8.4753e-10, 3.0023e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.292, 1.587, 1.8467),  # 1
    (-57.959, 1.6, None),
    (0.0, 1.573, None),
    (0.0, 2.71, None),
    (-4.598, 0.6, 1.8467),  # 5
    (-176.127, 0.369, None),
    (-15.853, 3.356, 1.7292),
    (-5.538, 0.2, None),
    (12.719, 3.735, 1.7292),
    (-27.956, 1.12, None),  # 10
    (0.0, 11.5, 1.9037),
    (0.0, 1.5, None),
    (0.0, 2.1, 1.5163),
    (0.0, -0.001026355, None),  # 14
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
