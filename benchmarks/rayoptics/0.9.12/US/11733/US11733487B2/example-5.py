"""Miniature camera lens, 6 elements, 5.49 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.3722, -0.0065635, 0.00049892, -0.0010957, -0.0063282, 0.011792, -0.0099584, 0.0042116, -0.00083723, 4.7146e-05),
    3: (-48.1127, 0.026865, -0.025008, -0.024481, 0.099061, -0.16012, 0.14662, -0.07789, 0.022316, -0.0026565),
    4: (0.0, -0.019883, 0.036186, -0.068566, 0.16737, -0.24887, 0.22488, -0.1209, 0.035384, -0.0042873),
    5: (66.9741, -0.0055878, 0.033048, 0.03166, -0.16716, 0.39709, -0.52226, 0.39211, -0.15762, 0.02647),
    6: (99.0, -0.11019, 0.17412, -0.56389, 1.2502, -1.8562, 1.7571, -1.016, 0.32492, -0.04372),
    7: (-3.9627, -0.11744, 0.12108, -0.16746, 0.12528, -0.017895, -0.069628, 0.070822, -0.029311, 0.0047291),
    8: (-99.0, -0.12442, 0.053962, 0.056489, -0.17504, 0.2072, -0.14541, 0.061615, -0.014445, 0.0014335),
    9: (-87.3503, -0.12248, 0.062812, -0.026796, 0.0093682, -0.0041058, 0.0022063, -0.00071773, 0.00010649, -5.2754e-06),
    10: (-92.5096, -0.0137, -0.02789, 0.023685, -0.011569, 0.0039568, -0.0010018, 0.00016873, -1.5736e-05, 5.9726e-07),
    11: (-56.6608, -0.063576, 0.039138, -0.026327, 0.015766, -0.0060571, 0.0013847, -0.0001841, 1.32e-05, -3.9527e-07),
    12: (-28.4442, -0.22839, 0.10776, -0.029494, 0.0054502, -0.00069486, 6.0098e-05, -3.3614e-06, 1.0956e-07, -1.5788e-09),
    13: (-9.8865, -0.092684, 0.036712, -0.0094526, 0.0016623, -0.00020446, 1.7195e-05, -9.3485e-07, 2.9427e-08, -4.0471e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6863, None),  # 1
    (1.937, 1.0745, 1.55),
    (5.2711, 0.1918, None),
    (-12.7936, 0.2534, 1.67),
    (-24.4261, 0.353, None),  # 5
    (24.6087, 0.2286, 1.62),
    (8.9259, 0.2782, None),
    (11.1748, 0.3357, 1.67),
    (8.357, 0.4304, None),
    (7.3859, 0.5486, 1.55),  # 10
    (-5.0378, 0.7733, None),
    (12.0546, 0.5, 1.54),
    (1.8128, 0.7018, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.221, None),  # 15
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
