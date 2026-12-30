"""Miniature camera lens, 6 elements, 2.92 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (2.481448, -0.08121734, 0.5617163, -7.467321, 46.56903, -166.8789, 344.7753, -386.3074, 189.6586, -12.28212),
    3: (0.0, -0.09055882, 0.1226056, -2.915358, 20.50429, -82.66021, 196.0405, -272.4284, 205.7, -65.27357),
    4: (0.0, -0.2327245, 1.249551, -8.533576, 30.24657, -64.22966, 79.65153, -55.21017, 19.98653, -3.539424),
    5: (0.0, -0.06361501, -1.34975, 10.34632, -43.86716, 109.568, -168.8272, 157.0866, -80.42072, 17.28385),
    6: (0.0, -0.3423649, -0.2574765, 8.189498, -37.75432, 92.56835, -138.1257, 125.7867, -63.94692, 13.81923),
    7: (0.0, -0.1742273, -0.06982851, 0.6269694, -1.952771, 3.368689, -3.369216, 2.007096, -0.6684162, 0.09625993),
    8: (0.0, 0.4283927, -0.8381816, 1.19481, -1.302147, 0.9744627, -0.4793113, 0.1478377, -0.02585711, 0.001948837),
    9: (0.0, 0.3891088, -0.0395796, -0.2414864, 0.2052467, -0.07597804, 0.01221369, 0.0003031229, -0.0003706086, 3.569197e-05),
    10: (-1.08695, 0.4260309, -0.5704172, 0.4500828, -0.2759017, 0.1263888, -0.03899617, 0.007387497, -0.000766167, 3.314196e-05),
    11: (0.0, 0.3995481, -0.4615161, 0.2752172, -0.1133668, 0.03591832, -0.008637803, 0.001407745, -0.0001318992, 5.244238e-06),
    12: (-2.004171, -0.1579061, -0.09248047, 0.1585154, -0.108249, 0.04310979, -0.01034071, 0.001464464, -0.0001127467, 3.639041e-06),
    13: (-2.411007, -0.1793145, 0.07167789, -0.009966863, -0.00470645, 0.002660347, -0.0005870657, 6.838773e-05, -4.152092e-06, 1.039027e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.067, None),  # 1
    (2.0579, 0.4965, 1.535),
    (10.4315, 0.3374, None),
    (-100.5008, 0.4971, 1.535),
    (-3.6061, 0.2652, None),  # 5
    (-1.3121, 0.2632, 1.671),
    (-3.8372, 0.055, None),
    (13.1749, 0.5438, 1.544),
    (-1.9908, 0.05, None),
    (16.2309, 0.329, 1.671),  # 10
    (-26.5528, 0.1156, None),
    (1.0117, 0.42, 1.614),
    (0.6922, 0.5417, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.4225, None),  # 15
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
