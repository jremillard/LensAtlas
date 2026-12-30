"""Miniature camera lens, 4 elements, 3.67 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.299, -0.0186, -0.00414, -0.00327, -0.00695),
    4: (4.4, 0.0485, 0.0543, -0.0724, 0.125),
    5: (10.0, 0.0154, -0.0179, 0.00541, -0.00177),
    6: (-0.369, 0.0154, -0.0179, 0.00541, -0.00177),
    7: (-1.043, 0.0677, -0.0718, 0.0385, -0.00726),
    8: (10.0, 0.014, -0.0228, 0.00591, -0.000567),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.385, 0.7, 1.51),  # 1
    (0.0, 0.5, 1.52),
    (0.0, 0.05, 1.6),
    (4.145, 0.698, None),
    (47.391, 1.136, 1.69),  # 5
    (-2.459, 0.387, None),
    (-1.121, 0.6, 1.59),
    (-18.762, 0.3, None),  # 8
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
