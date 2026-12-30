"""Projection lens, 11 elements, 8.368 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.42  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.820769, 6.85213e-06, -2.86447e-09, 1.5019e-12, -1.94563e-16),
    2: (-0.800748, 6.07445e-06, -3.2156e-09, 9.11092e-13, -1.70848e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (279.112, 7.9, 1.49018),  # 1
    (279.112, 1.65, None),
    (75.173, 3.54, 1.7859),
    (25.091, 9.22, None),
    (62.401, 3.5, 1.834),  # 5
    (23.965, 11.74, None),
    (-52.261, 3.0, 1.7725),
    (109.727, 4.68, None),
    (58.067, 2.83, 1.84666),
    (36.862, 18.01, 1.61293),  # 10
    (-40.702, 55.96, None),
    (48.468, 3.0, 1.84666),
    (207.724, 11.73, None),
    (0.0, 13.32, None),
    (-19.513, 1.01, 1.84666),  # 15
    (29.283, 6.84, 1.48749),
    (-20.093, 0.47, None),
    (62.223, 5.46, 1.48749),
    (-29.213, 0.3, None),
    (92.477, 4.19, 1.69895),  # 20
    (-63.528, 11.32, None),
    (0.0, 23.0, 1.51633),
    (0.0, 2.75, None),
    (0.0, 3.0, 1.51633),
    (0.0, 0.02741045, None),  # 25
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
