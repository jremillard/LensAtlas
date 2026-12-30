"""Comparison example, pickup lens for a small camera, 4 elements, 3.799 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.2277, 0.01506, -0.001981, -0.0009393, 0.0002354),
    2: (0.0, -0.0004867, -0.003141, 0.000542, -2.214e-07),
    5: (0.0, -0.01278, 0.0009956, -0.004357, 0.002534),
    6: (0.0, -0.009681, -0.003167, -0.004366, 0.002074),
    7: (0.0, 0.0274, 0.0196, -0.0108, 0.006145),
    10: (-0.2896, 0.02136, 0.012, -0.002574, 0.0009287),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.55, 0.9, 1.53),  # 1
    (-3.3, 1.25, None),
    (0.0, 0.05, None),
    (0.0, 0.07, None),
    (1.821, 0.85, 1.53),  # 5
    (-5.661, 0.3, None),
    (-1.58, 0.7, 1.583),
    (2.647, 0.04, None),
    (2.647, 1.7, 1.53),
    (-2.051, 1.3958, None),  # 10
    (0.0, 1.0, 1.523),
    (0.0, 0.8361089, None),  # 12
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
