"""Miniature camera lens, 5 elements, 3.63 mm, f/1.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0002619, 1.54e-05, 8.507e-06, 5.916e-08, -2.389e-08),
    2: (0.061, -0.0002581, -4.353e-05, 5.451e-06, 3.076e-06, 5.267e-08),
    3: (-0.003981, -0.003463, -0.0002546, -1.673e-05, -2.546e-07, 2.474e-07),
    5: (0.0, 0.0004113, -0.0001708, -2.565e-05, 8.466e-08, 1.321e-06),
    6: (0.0, -0.001013, 0.0007391, -0.0001597, -3.815e-05, 1.202e-05),
    7: (0.0, 0.003056, -0.0002937, -7.596e-05, -3.376e-06, 4.252e-06),
    8: (0.842, -0.008148, -0.0002056, 5.995e-05, 2.333e-05, 6.343e-06),
    9: (0.0, 0.007904, -0.001777, 4.417e-05, 2.59e-05, -2.6e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.217, 0.23, 1.53),  # 1
    (3.999, 3.239, None),
    (4.885, 2.5, 1.53),
    (0.0, 2.551, 1.53),
    (-4.934, 0.05, None),  # 5
    (5.952, 1.984, 1.53),
    (-16.639, 2.126, None),
    (-3.123, 0.2, 1.53),
    (-30.474, 0.372686, None),  # 9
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
