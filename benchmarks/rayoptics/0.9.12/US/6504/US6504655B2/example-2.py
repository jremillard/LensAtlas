"""Wide converter, 16 elements, 3.736 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (0.0, 0.00029906, -3.2206e-06, 2.7902e-07, -7.9353e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (469.2325, 3.0, 1.51633),  # 1
    (-469.2325, 0.2, None),
    (48.8078, 2.0, 1.7725),
    (22.4968, 5.6, None),
    (86.4408, 2.0, 1.7725),  # 5
    (18.8926, 9.2, None),
    (23.7015, 6.0, 1.57501),
    (-74.3906, 0.6, None),
    (0.0, 1.0, 1.5168),
    (0.0, 4.204, None),  # 10
    (22.2121, 1.1, 1.8061),
    (8.6992, 2.85, None),
    (-40.9154, 1.0, 1.5168),
    (8.3011, 3.0, 1.84666),
    (20.0294, 19.833, None),  # 15
    (0.0, 1.0, None),
    (32.0291, 1.8, 1.8061),
    (-179.4433, 0.1, None),
    (9.4557, 5.0, 1.67003),
    (-12.702, 3.95, 1.84666),  # 20
    (7.7984, 1.2, None),
    (-1708.3816, 1.75, 1.80518),
    (-31.0757, 0.8, None),
    (12.0582, 2.3, 1.835),
    (63.5771, 3.0, None),  # 25
    (111.2911, 1.9, 1.66547),
    (-22.0165, 1.0, None),
    (0.0, 2.9, 1.5168),
    (0.0, 1.6, None),
    (0.0, 0.8, 1.5168),  # 30
    (0.0, 1.215464, None),  # 31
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
