"""Miniature camera lens, 6 elements, 5.07 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.4302, 0.41028, -0.5635, 1.0135, -1.0689, -0.32971, 3.1762, -4.7521, 3.232, -0.86584),
    2: (-22.9054, -0.036153, 0.27066, -1.9148, 9.52, -29.18, 55.731, -64.84, 42.096, -11.728),
    3: (99.0, -0.055216, -0.10718, 2.3877, -13.352, 44.719, -95.079, 124.88, -92.736, 29.805),
    4: (-1.3684, -0.017766, 0.95762, -9.959, 88.567, -495.01, 1746.8, -3764.5, 4517.4, -2308.9),
    5: (-99.0, -0.15866, -0.012947, 0.38271, 5.8192, -46.5, 163.24, -311.12, 310.58, -126.88),
    6: (-99.0, -0.13259, 0.32935, -1.5618, 7.4177, -21.511, 39.349, -44.515, 28.089, -7.491),
    7: (66.0685, -0.034061, -0.15579, 0.39904, -0.6411, 0.62964, -0.3584, 0.11548, -0.019347, 0.001265),
    8: (-0.2991, 0.31771, -0.90559, 1.1588, -0.85248, 0.36609, -0.087587, 0.0099714, -0.00019369, -3.6477e-05),
    9: (-1.6634, 0.35262, -0.73595, 0.67514, -0.2563, -0.03512, 0.071664, -0.027753, 0.0047855, -0.00031943),
    10: (-17.0609, -0.10575, 0.51565, -0.8088, 0.65761, -0.31953, 0.096073, -0.017503, 0.0017683, -7.5933e-05),
    11: (-14.0191, 0.0024819, 0.02622, -0.057806, 0.042506, -0.01861, 0.0053255, -0.00095436, 9.5727e-05, -4.072e-06),
    12: (-99.0, 0.030495, -0.19229, 0.19233, -0.10055, 0.031615, -0.0061539, 0.00072058, -4.6044e-05, 1.2169e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2518, 0.6526, 1.55),  # 1
    (5.5758, 0.1704, None),
    (16.2359, 0.4, 1.67),
    (2.8215, 0.1794, None),
    (-342.9639, 0.26, 1.55),  # 5
    (-52.0815, 0.7081, None),
    (-14.3838, 0.7173, 1.64),
    (-3.4715, 0.1025, None),
    (-1.8885, 0.24, 1.55),
    (-3.0711, 0.107, None),  # 10
    (-3.6604, 0.33, 1.54),
    (9.8878, 0.2356, None),
    (0.0, 0.13, 1.52),
    (0.0, 0.5, None),  # 14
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
