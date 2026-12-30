"""Infrared projection lens, 3 elements, 4.21 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.56933, -0.044723, 0.78899, -0.85113, -5.2859, 26.305, -43.439, 26.8),
    4: (-64.109, 0.70392, -1.9684, -0.84112, 37.495, 25.047, -731.62, 1519.7),
    5: (-12.605, -1.6827, -4.5415, 15.233, 132.64, -254.33, -4994.8, 17181.0),
    6: (-0.53884, -8.1457, 41.344, -383.41, 2860.6, -7040.4, -90046.0, 530150.0),
    7: (15.905, -0.45233, 2.2066, -50.738, 428.78, -2006.7, 4492.3, -3414.2),
    8: (-0.11935, -0.44631, 1.5716, -9.2085, 23.237, -20.087, -53.768, 98.85),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.406, None),  # 1
    (0.0, -0.406, None),
    (0.827, 0.829, 1.62),
    (1.302, 0.248, None),
    (0.668, 0.263, 1.62),  # 5
    (0.302, 1.003, None),
    (-2.374, 0.482, 1.62),
    (-0.832, 0.503, None),  # 8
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
