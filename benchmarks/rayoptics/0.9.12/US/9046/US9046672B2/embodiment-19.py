"""Miniature camera lens, 6 elements, 4.141 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.555, -0.0215, -5.21e-05, -0.0499, 0.0647, -0.029),
    3: (0.0, -0.0903, 0.0529, 0.00363, 0.102, -0.0815),
    4: (0.0, -0.0575, 0.0612, 0.0341, 0.0828, -0.103),
    5: (-14.8, 0.0324, -0.157, 0.141, -0.0303, -0.0239),
    6: (0.0, 0.0795, -0.22, 0.353, -0.281, 0.128),
    7: (12.9, -0.0214, -0.11, 0.309, -0.32, 0.142),
    8: (0.0, -0.0936, -0.0268, 0.0695, 0.113, -0.132),
    9: (0.0, -0.0492, -0.00757, 0.0014, 0.134, -0.0801),
    10: (0.0, 0.0868, -0.215, 0.13, -0.0343, 0.00141),
    11: (-1.89, 0.124, -0.181, 0.0997, -0.0277, 0.0031),
    12: (-148.0, -0.0945, -0.0253, 0.0277, -0.00611, 0.000437),
    13: (-9.57, -0.0618, 0.0128, -0.00232, 0.000226, -7.54e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.638, 0.365, 1.544),
    (3.058, 0.09, None),
    (2.717, 0.461, 1.544),
    (-6.816, 0.089, None),  # 5
    (-6.985, 0.205, 1.639),
    (3.564, 0.234, None),
    (23.122, 0.399, 1.639),
    (-7.182, 0.491, None),
    (-4.465, 0.486, 1.639),  # 10
    (-4.657, 0.14, None),
    (5.645, 0.732, 1.534),
    (1.7, 0.161, None),
    (0.0, 0.27, 1.516),
    (0.0, 0.58, None),  # 15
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
