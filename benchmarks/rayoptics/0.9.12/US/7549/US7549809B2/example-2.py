"""Miniature camera lens, 4 elements, 5.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-4.9069, -0.0095738, -0.0021713, -0.00058771, 0.0, 0.0),
    3: (0.5794, 0.00066482, -0.00038456, 0.00015379, 0.0, 0.0),
    4: (-0.46156, 0.031533, -0.0017201, 0.0012955, 0.0, 0.0),
    6: (-2.2079, -0.018636, 0.0043948, -0.00056407, 5.2584e-05, -2.212e-06),
    7: (-1.57638, -0.018925, 0.0014664, -6.6127e-05, 1.0534e-06, -2.4646e-07),
    8: (-2.0, -0.02121, 0.002068, -0.00011929, 1.5919e-06, 4.1411e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (8.629, 1.992, 1.48749),
    (-2.769, 1.132, None),
    (-1.614, 0.7, 1.5834),
    (-12.444, 1.617, 1.53048),  # 5
    (-2.221, 0.1, None),
    (2.699, 1.408, 1.53048),
    (2.062, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 1.188524, None),  # 10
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
