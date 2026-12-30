"""Infrared lens with four plastic lenses, 4 elements, 3.43 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.28529, 0.017404, -0.0023753, 0.0041821, 0.0039124, 0.00047498, -0.0026507, 0.0010737),
    2: (0.25985, 0.019343, 0.023848, -0.018802, -0.0096682, 0.031199, -0.010243, -0.00451),
    4: (56.636, -0.096725, -0.025137, -0.016071, 0.016859, -0.01204, 0.0070591, -0.025916),
    5: (-52.578, -0.040747, -0.017986, -0.041106, 0.016502, 0.0068849, -0.0070619, 0.0011693),
    6: (-127.74, 0.01321, 0.029626, -0.074482, 0.05139, -0.019515, 0.004176, -0.00042138),
    7: (-1.0673, 0.093357, -0.05117, 0.027274, -0.0075335, 0.0016643, -0.00053221, 8.4247e-05),
    8: (-25.778, -0.06756, -0.0052774, 0.0066632, 0.00054469, -0.00074001, 0.00014224, -9.2006e-06),
    9: (-7.2869, -0.022233, -0.01391, 0.0093622, -0.0027588, 0.00041883, -2.9967e-05, 7.1554e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.84, 0.926, 1.6205),  # 1
    (3.799, 0.16, None),
    (0.0, 0.483, None),
    (-7.915, 0.653, 1.6205),
    (-21.203, 0.198, None),  # 5
    (-6.487, 0.67, 1.6205),
    (-1.281, 0.232, None),
    (6.827, 0.662, 1.6205),
    (1.412, 0.568, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.2, None),  # 11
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
