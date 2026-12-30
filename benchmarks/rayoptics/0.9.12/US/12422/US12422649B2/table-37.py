"""Camera lens, 5 elements, 15.908 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.79  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.7933, 0.00030421, 1.016e-05, -5.0428e-08, 9.5409e-10, -3.4494e-11),
    2: (-1.093, 0.00030023, 7.2448e-06, 2.6079e-08, 8.1206e-10, 4.8022e-12),
    9: (5.5363, 0.00024654, 1.2168e-06, 1.9132e-07, -9.8778e-09, 2.2207e-10),
    10: (21.3948, 0.00033386, 1.5573e-06, 1.0879e-07, -7.3063e-10, -2.6058e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.7488, 2.9733, 1.74),  # 1
    (-12.8647, -0.4026, None),
    (0.0, 5.5931, None),
    (-150.0, 3.0, 1.6),
    (-10.1586, 0.3908, None),  # 5
    (10.3575, 3.7877, 1.62),
    (-18.8635, 2.5381, 1.67),
    (5.9409, 4.141, None),
    (15.5613, 3.5281, 1.75),
    (22.2277, 0.6389, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 3.1538, None),  # 12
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
