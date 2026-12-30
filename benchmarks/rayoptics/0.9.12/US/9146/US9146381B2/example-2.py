"""Miniature camera lens, 6 elements, 4.22 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.4974, 0.09892, -0.064528, 0.025042, -0.021703, 0.01734, -0.011574),
    3: (-11.374, -0.056664, -0.0069849, 0.012721, -0.0040536, -0.033581, 0.020664),
    4: (-11.322, 0.037292, -0.013096, 0.038509, -0.051442, 0.0066747, 0.010786),
    5: (-18.051, 0.087423, -0.022345, -0.014869, 0.029339, -0.045022, 0.015045),
    6: (1.4972, -0.16718, 0.012722, -0.045662, 0.030391, -0.0040869, -0.0045185),
    7: (-0.4567, -0.12299, -0.015802, 0.010887, 0.0014004, 0.0036477, 0.0),
    8: (-1.8842, -0.018845, -0.0030438, -0.0018151, 0.0013788, 0.0014676, -0.0011351),
    9: (0.26464, 0.010015, -0.0026715, 0.00067644, -0.0006046, -0.00057155, -3.2419e-05),
    10: (2.6278, 0.057178, -0.012552, -0.03501, 0.030819, -0.010493, 0.001548),
    11: (-4.4774, -0.054551, 0.036918, -0.029564, 0.0094023, 0.00020002, -0.00027523),
    12: (-1.0, -0.07767, -0.0011718, 0.007569, -0.0017146, 0.00013046, -1.7386e-07),
    13: (-6.1679, -0.041667, 0.010225, -0.0020584, 0.00024935, -1.8447e-05, 6.4668e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.221, None),  # 1
    (1.993, 0.547, 1.565),
    (10.362, 0.25, None),
    (-2.469, 0.265, 1.64),
    (-5.634, 0.058, None),  # 5
    (2.269, 0.265, 1.64),
    (2.046, 0.112, None),
    (2.882, 0.494, 1.535),
    (11.375, 0.605, None),
    (-3.162, 0.649, 1.535),  # 10
    (-1.276, 0.124, None),
    (13.612, 0.84, 1.535),
    (1.3, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.343, None),  # 15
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
