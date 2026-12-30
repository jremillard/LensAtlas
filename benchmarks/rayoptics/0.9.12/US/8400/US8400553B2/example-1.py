"""Miniature camera lens, 4 elements, 3.826 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.3958, -0.01605063, -0.01775217, -0.006375651, 0.0004748431, 4.36201e-10),
    2: (-1.190565, -0.005277988, -0.01839253, 0.02428842, -0.0171903, -0.005112581),
    3: (-39.39273, -0.02664002, 0.01480557, 0.03191975, -0.01979631, -0.0005765508),
    4: (-4.688682, 0.0166703, 0.003200116, 0.00765428, 0.004990931, -0.004838134),
    5: (-24.82154, 0.02235895, -0.02260976, 0.002037356, -0.001154134, 0.001266289),
    6: (-3.630105, -0.05200594, 0.01363934, -0.01010547, 0.003408508, -0.0001315153),
    7: (1.283276, -0.09883002, 0.001871959, 0.004390132, 0.0005697594, -0.0002881071),
    8: (-4.611259, -0.06158202, 0.01693792, -0.004542361, 0.0007185683, -4.683602e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.9625, 0.986, 1.4845),  # 1
    (-2.4131, 0.1, None),
    (4.525, 0.38, 1.607),
    (1.6291, 0.738, None),
    (-5.4217, 0.887, 1.5311),  # 5
    (-1.1993, 0.1, None),
    (5.8636, 0.774, 1.5311),
    (1.1153, 0.807, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.037069, None),  # 10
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
