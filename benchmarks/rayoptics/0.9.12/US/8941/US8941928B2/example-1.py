"""Miniature camera lens, 6 elements, 4.518 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.4806891, -0.05447354, 0.2292691, -0.442762, 0.5114856, -0.3218191, 0.1334849, -0.06204166, 0.02532968),
    3: (49.0, 0.001543536, -0.02799014, 0.0596559, -0.009392961, -0.01781365, -0.005077875, 0.009837076, -0.001977382),
    4: (-5.83484, 0.03631121, -0.2888645, 0.6500453, -0.9680495, 0.9606194, -0.6096039, 0.2128046, -0.03774622),
    5: (-20.91332, 0.0574403, -0.08074278, 0.5551735, -1.221753, 1.346759, -0.780908, 0.2086885, -0.01482585),
    6: (1.323272, 0.03118464, -0.09413811, -0.07916748, 0.5320772, -0.8019909, 0.5270956, -0.1230446, -0.0001540664),
    7: (-51.0, -0.1902592, 0.9177869, -2.688716, 4.791208, -5.606875, 4.249326, -1.924712, 0.3995757),
    8: (8.060323, -0.01779618, 0.03698928, 0.05935935, -0.3345528, 0.4194717, -0.2204471, 0.03072058, 0.003865754),
    9: (-11.86102, 0.2825335, -0.3895047, -0.0822572, 0.278132, -0.1268307, 0.04540316, -0.0223277, 0.004625191),
    10: (-38.08039, 0.3300025, -0.2117554, -0.2354852, 0.130817, 0.05821524, -0.03125579, -0.004412599, 0.002430382),
    11: (-51.0, 0.2011025, -0.1215072, -0.1245902, 0.05805158, 0.02501786, -0.01049155, -0.00156148, 0.0006329388),
    12: (49.00001, 0.1628297, -0.4879558, 0.2705169, -0.005021173, -0.04466052, 0.02144666, -0.00524901, 0.0005577315),
    13: (-7.18533, 0.05186734, -0.2628894, 0.2290197, -0.07993293, 0.0009233303, 0.008076087, -0.002437536, 0.0002401122),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.169, None),  # 1
    (1.8752, 0.65, 1.53391),
    (15.9866, 0.1, None),
    (5.1292, 0.35, 1.63351),
    (2.2174, 0.283, None),  # 5
    (5.0229, 0.55, 1.53391),
    (134.2462, 0.432, None),
    (-6.5626, 0.829, 1.53391),
    (-1.3461, 0.108, None),
    (-2.0863, 0.45, 1.63351),  # 10
    (-3.6229, 0.239, None),
    (-51.8168, 0.607, 1.53391),
    (1.5621, 0.7, None),
    (0.0, 0.11, 1.51633),
    (0.0, 0.095, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
