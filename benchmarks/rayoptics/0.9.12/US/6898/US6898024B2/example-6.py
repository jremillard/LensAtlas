"""Objective for blue-laser discs with a thin element against coma, NA 0.7, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.001, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -0.000999, 9.7e-07, 0.0, 0.0, 0.0),
    3: (0.0, -0.001, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.000999, 9.7e-07, 0.0, 0.0, 0.0),
    5: (-0.65, 0.00146, -0.000538, -0.0002, -3.36e-05, -5.5e-06),
    6: (0.0, 0.0209, -0.00489, 0.000968, -0.000128, 8.13e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5, 1.5066),  # 1
    (0.0, 1.5, None),
    (0.0, 0.5, 1.5066),
    (0.0, 1.75, None),
    (1.489, 2.0, 1.5066),  # 5
    (-4.645, 1.19, None),
    (0.0, 0.3, 1.6233),
    (0.0, 0.0, None),  # 8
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
