"""Miniature camera lens, 5 elements, 1.8143 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -0.001382, -5.94e-05, -2.04e-05, 1.329e-05, -1.48e-06),
    4: (-3.239, 0.002611, -0.0005595, 0.0004714, -9.447e-05, 8.522e-06),
    8: (-0.32, -0.0006592, -0.038, 0.055, -0.044, 0.013),
    10: (4.844, -0.045, 0.047, -0.013, -0.0006034, 0.0008925),
    11: (-0.475, -0.047, 0.061, -0.055, 0.043, -0.015),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.003, 0.996, 1.74),  # 1
    (2.721, 1.602, None),
    (-187.88, 3.283, 1.65),
    (59.08, 2.119, None),
    (4.979, 3.282, 1.63),  # 5
    (-4.979, 0.219, None),
    (0.0, -0.089, None),
    (3.45, 1.628, 1.54),
    (-2.594, 0.082, None),
    (-5.665, 0.417, 1.63),  # 10
    (2.632, 1.095, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.53, None),
    (0.0, 0.4, 1.5),
    (0.0, 0.2, None),  # 15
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
