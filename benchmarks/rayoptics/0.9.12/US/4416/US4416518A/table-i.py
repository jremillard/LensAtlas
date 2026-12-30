"""Zoom lens, 9 elements, 7.95 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.42139, -0.000168578, 2.73671e-06, -6.58215e-08, 5.4659e-10),
    8: (-1.07632, -1.89696e-05, 3.04327e-07, -5.0192e-09, 2.90044e-11),
    10: (-2.90598, -2.27969e-05, -1.91999e-07, 1.14049e-09, -1.55755e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (111.111, 2.962, 1.704485),  # 1
    (43.91, 11.099, 1.622857),
    (876.647, 0.05, None),
    (53.395, 6.503, 1.622857),
    (129.296, 2.936, None),  # 5
    (-17.988, 1.113, 1.591288),
    (8.261, 1.896, None),
    (35.029, 3.542, 1.550192),
    (-39.013, 59.841, None),
    (25.384, 2.982, 1.654137),  # 10
    (-62.563, 7.889, None),
    (309.102, 3.025, 1.622857),
    (-18.23, 0.05, None),
    (-68.031, 0.802, 1.812529),
    (13.76, 1.032, None),  # 15
    (25.702, 2.726, 1.622857),
    (-30.82, 22.14, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
