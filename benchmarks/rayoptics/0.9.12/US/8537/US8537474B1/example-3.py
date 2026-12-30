"""Miniature camera lens, 3 elements, 3.13 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.21909, -0.0095164, -0.1433, 0.31678, -0.62634, 0.0, 0.0),
    2: (50.0, -0.12096, 0.059601, -0.76228, 0.73072, 0.0, 0.0),
    4: (0.13265, -0.049637, 0.13914, 0.7035, -2.0442, 2.0196, -0.53313),
    5: (-6.4148, -0.21854, 0.51289, -0.30467, 0.12823, 0.24972, -0.20392),
    6: (-5.7788, -0.20436, 0.13463, -0.059634, 0.013326, 0.0014838, -0.00079376),
    7: (-4.5007, -0.14367, 0.058812, -0.015766, -0.0025177, 0.001843, -0.00018629),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.319, 0.532, 1.544),  # 1
    (40.0, 0.0, None),
    (0.0, 0.459, None),
    (-1.249, 0.574, 1.64),
    (-1.835, 0.487, None),  # 5
    (1.388, 0.491, 1.535),
    (1.182, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.427, None),  # 9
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
