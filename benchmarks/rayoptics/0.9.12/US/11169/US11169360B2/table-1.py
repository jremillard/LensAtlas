"""Miniature camera lens, 4 elements, 2.72 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.9922, -0.20491, 2.4453, -25.853, 159.96, -623.23, 1528.5, -2293.1, 1920.7, -689.77),
    2: (7.6291, 0.0019359, -1.3597, 20.422, -184.9, 1009.8, -3417.1, 6986.0, -7910.0, 3805.8),
    3: (-99.0, -0.42629, 2.8164, -44.648, 370.11, -1887.0, 5894.6, -10862.0, 10618.0, -4088.8),
    4: (54.6114, -0.29015, 1.0328, -8.2574, 39.728, -137.69, 334.93, -524.91, 464.7, -174.09),
    5: (-98.6205, -0.34369, 1.2764, -3.1943, 1.6603, 23.807, -85.133, 135.94, -112.09, 38.597),
    6: (-4.9748, -0.60313, 1.6747, -5.8772, 20.478, -52.559, 90.899, -94.501, 52.161, -11.694),
    7: (-4.7012, -0.85236, 0.98531, -0.83368, 0.59184, -0.31146, 0.11035, -0.024584, 0.0030968, -0.00016761),
    8: (-3.7295, -0.47087, 0.5688, -0.50103, 0.30421, -0.12153, 0.030137, -0.0041937, 0.00026005, -2.3079e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1755, 0.6152, 1.55),  # 1
    (3.0253, 0.278, None),
    (-96.597, 0.22, 1.67),
    (6.3315, 0.126, None),
    (-4.4811, 0.4504, 1.55),  # 5
    (-1.4917, 0.4524, None),
    (1.2218, 0.367, 1.55),
    (0.7729, 0.3367, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3042, None),  # 10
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
