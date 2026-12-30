"""Miniature camera lens, 5 elements, 4.47 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.2157, 0.20908, -0.18221, 0.14495, -0.085884, 0.025244, -0.014028),
    2: (-0.0, -0.013926, 0.047493, -0.18645, 0.25841, -0.20432, 0.06188),
    4: (-50.0, 0.022828, -0.032682, 0.24848, -0.66268, 0.84226, -0.39181),
    5: (-23.389, 0.02567, -0.05685, 0.17988, -0.28477, 0.20324, -0.031277),
    6: (-23.104, -0.27698, -0.13732, 0.27969, -0.32845, 0.2247, 0.0),
    7: (-0.50407, -0.11223, -0.083955, 0.12617, -0.02851, 0.010176, 0.0),
    8: (3.9702, -0.0019047, 0.069341, -0.16237, 0.19591, -0.10404, 0.021198),
    9: (-3.5395, -0.12808, 0.12266, -0.096383, 0.044485, -0.0095436, 0.0005382),
    10: (-109.54, -0.020401, -0.021899, 0.008603, -0.00072193, -0.00011843, 1.7748e-05),
    11: (-9.8912, -0.057491, 0.015929, -0.0049956, 0.0010502, -0.00012645, 6.3873e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.663, 0.674, 1.544),  # 1
    (-18.277, -0.008, None),
    (0.0, 0.058, None),
    (-14.26, 0.3, 1.634),
    (5.788, 0.508, None),  # 5
    (-3.244, 0.332, 1.634),
    (-6.291, 0.255, None),
    (-3.154, 0.96, 1.544),
    (-0.789, 0.184, None),
    (-4.482, 0.4, 1.53),  # 10
    (1.183, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.811, None),  # 13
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
