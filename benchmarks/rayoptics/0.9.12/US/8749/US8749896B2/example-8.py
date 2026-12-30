"""Miniature camera lens, 6 elements, 4.532 mm, f/2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.1833952, -0.01535983, 0.1062307, -0.2735594, 0.3710392, -0.2228176, 0.04345251, -0.00229902, 0.007523693),
    3: (12.38125, -0.002954144, -0.05939095, 0.07662023, -0.1255806, 0.1339711, -0.08297518, 0.05792007, -0.03927949),
    4: (13.74225, 0.01908019, -0.3226306, 0.7046475, -1.583125, 2.119043, -1.413805, 0.3795057, -0.027678),
    5: (-41.17926, 0.06444093, -0.176977, 0.9729473, -2.649801, 3.466974, -2.251533, 0.6458755, -0.04795414),
    6: (0.103277, -0.006762854, -0.01086774, -0.07762822, 0.1976697, -0.2576459, 0.1747149, -0.03964381, -0.001287409),
    7: (33.24725, -0.1124859, 0.7187649, -2.357139, 4.518286, -5.352693, 3.904846, -1.660437, 0.3264048),
    8: (0.546489, 0.03938132, 0.02206815, 0.1262596, -0.3621144, 0.3882727, -0.198495, 0.03430175, 0.001410283),
    9: (-17.3392, 0.04116578, -0.171799, -0.008707967, 0.3118141, -0.4017454, 0.2591826, -0.08329985, 0.009987172),
    10: (-0.3453547, 0.03838282, -0.1325073, 0.01473555, 0.02562314, -0.01410064, -0.001222629, 0.002003821, -6.177371e-05),
    11: (-46.40462, -0.0008309463, -0.03636417, -0.01524374, 0.002988287, 0.002618097, 0.0001766902, -6.381131e-05, -2.179057e-05),
    12: (-2.633643, 0.002298209, -0.3770349, 0.2113827, 0.000460004, -0.02846389, 0.01062647, -0.002175739, 0.0002116734),
    13: (-6.542275, 0.0542909, -0.2517593, 0.1913115, -0.05588356, -0.001108359, 0.005527084, -0.001638062, 0.0001718173),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.099, None),  # 1
    (1.8609, 0.748, 1.53391),
    (5.7157, 0.207, None),
    (6.807, 0.36, 1.63351),
    (2.495, 0.115, None),  # 5
    (4.1363, 0.568, 1.53391),
    (-10.4865, 0.489, None),
    (-2.8375, 0.486, 1.53391),
    (-1.9578, 0.104, None),
    (4.5681, 0.49, 1.63351),  # 10
    (2.8568, 0.341, None),
    (3.8981, 0.644, 1.53391),
    (1.7249, 0.7, None),
    (0.0, 0.11, 1.51633),
    (0.0, 0.153, None),  # 15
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
