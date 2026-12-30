"""Infrared lens with one glass and four plastic lenses, 5 elements, 4.29 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (3.8004, 0.017605, -0.0046804, 0.00039942, 3.6836e-05, -3.0842e-05, 6.1779e-06, -4.3813e-07),
    2: (-0.075235, 0.044391, 0.0053929, -0.0038366, 0.0007615, 0.0014384, -0.00092273, 0.00019933),
    4: (20.173, 0.0089612, -0.010051, 0.011991, -0.0086366, 0.0032395, -0.0005506, 2.9672e-05),
    5: (-0.70524, 0.03715, -0.019357, 0.0074354, -0.0020596, 0.00030196, -1.0752e-05, -6.109e-07),
    6: (4.3796, -0.007564, -0.0013425, 0.0020917, -0.0013933, 0.00041796, -5.936e-05, 3.3298e-06),
    7: (-4.2584, -0.015752, 0.013571, -0.0041846, 0.00041577, 0.00013853, -5.0107e-05, 4.9e-06),
    8: (-5.8959, 0.00017611, 0.0022411, -0.0001003, -4.3496e-05, 0.0, 0.0, 0.0),
    9: (-0.13007, 0.00039361, -0.0014468, 0.00032237, 3.5032e-05, -1.0904e-05, 0.0, 0.0),
    10: (-185.83, -0.018686, -8.5804e-05, 1.1579e-05, 0.00012675, -7.3809e-06, -1.6901e-06, 9.3205e-08),
    11: (157.26, -0.00157, -0.00093068, 0.0006015, -8.5972e-05, 2.9712e-06, 1.3616e-06, -2.0003e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.834, 0.785, 1.5366),  # 1
    (1.813, 1.359, None),
    (0.0, 0.025, None),
    (11.138, 2.122, 1.5366),
    (-1.914, 0.033, None),  # 5
    (7.288, 1.285, 1.6236),
    (1.862, 0.436, None),
    (4.796, 1.944, 1.6832),
    (-5.307, 0.04, None),
    (-16.725, 0.558, 1.6236),  # 10
    (29.332, 1.085, None),
    (0.0, 0.3, 1.51),
    (0.0, 2.35, None),  # 13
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
