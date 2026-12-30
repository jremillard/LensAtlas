"""Projection lens, 4 elements, 159.97 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1266.983412  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.52483, 7.11914e-08, 2.73328e-12, 8.39494e-17, 8.82959e-22),
    5: (-0.659654, 1.59387e-08, 6.75411e-13, -2.84273e-17, -7.31435e-22),
    7: (-0.375923, -5.18146e-07, 3.92901e-10, -1.26009e-13, 1.32591e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 7.0, 1.492),  # 1
    (800.0, 155.0, None),
    (4411.585, 28.0, 1.51633),
    (-206.29, 1.0, None),
    (147.522, 27.0, 1.492),  # 5
    (-2536.109, 165.0, None),
    (-91.828, 4.0, 1.492),
    (0.0, 9.97, None),
    (0.0, 10.0, 1.51633),
    (0.0, -0.000156, None),  # 10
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
