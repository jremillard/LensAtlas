"""Wide-angle lens, 6 elements, 1.77 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.09  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-32.818, -0.10535, 0.10018, -0.416, 1.3219, -2.492, 2.9325, -2.0852, 0.81447, -0.13405),
    4: (-8.2249, -0.10564, 1.6012, -16.694, 109.39, -447.27, 1152.4, -1815.0, 1594.9, -598.34),
    6: (-31.756, 0.14264, -3.2841, 41.713, -309.24, 1403.2, -3962.8, 6792.6, -6470.6, 2628.2),
    7: (2.6892, -0.74849, 5.3613, -26.999, 91.581, -207.61, 307.01, -282.11, 145.21, -31.796),
    8: (-93.262, -0.076494, 0.57454, -4.0183, 14.903, -35.224, 53.042, -48.733, 24.737, -5.279),
    9: (-9.9623, 0.026779, 0.10544, -0.5758, 1.3792, -2.2759, 2.5846, -1.8757, 0.76945, -0.13415),
    10: (-7.1044, -0.098558, 0.26839, -0.34959, 0.28807, -0.13878, 0.026867, 0.003924, -0.0022632, 0.00021949),
    11: (-3.8271, -0.057523, 0.081363, -0.20993, 0.40468, -0.47925, 0.35924, -0.16154, 0.039652, -0.0040844),
    12: (-42.46, -0.39168, 0.47802, -0.70831, 0.78366, -0.58086, 0.27605, -0.078817, 0.012176, -0.00077868),
    13: (-60.962, -0.087448, 0.041227, -0.02248, 0.010155, -0.0029812, 0.00043537, 5.5143e-06, -1.0151e-05, 8.91e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.183, 0.5, 1.8),  # 1
    (1.251, 1.176, None),
    (-7.858, 0.826, 1.64),
    (-2.801, 0.061, None),
    (0.0, 0.063, None),  # 5
    (10.645, 0.68, 1.54),
    (-1.964, 0.04, None),
    (2.327, 0.33, 1.68),
    (1.342, 0.136, None),
    (2.325, 1.08, 1.54),  # 10
    (-2.351, 0.646, None),
    (-3.743, 0.555, 1.66),
    (3.127, 0.193, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.4, None),  # 15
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
