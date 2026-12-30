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
    1: (0.0, -5.097e-07, -7.73e-10, 1.995e-13, -4.524e-18, -1.88e-19, -1.193e-22),
    2: (0.0, 8.316e-07, 1.082e-10, 2.556e-13, 2.097e-16, -1.774e-19, 1.267e-24),
    3: (-1.0, -5.667e-07, 2.059e-10, 5.796e-14, -1.304e-17, -8.578e-21, 1.444e-23),
    4: (-1.0, -4.985e-07, -6.42e-11, -1.663e-13, -4.377e-18, 4.216e-20, 4.502e-24),
    5: (0.01, -7.325e-06, 7.335e-09, -9.409e-12, 4.257e-15, -1.522e-19, -3.5e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.647, 9.0, 1.491),  # 1
    (117.896, 17.002, None),
    (96.13, 26.0, 1.491),
    (-61.351, 35.699, None),
    (-42.571, 2.0, 1.491),  # 5
    (0.0, 8.2, 1.46),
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
