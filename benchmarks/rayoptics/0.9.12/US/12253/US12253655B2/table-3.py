"""Miniature camera lens, 5 elements, 7.48 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.757, 0.03289, -0.00139, 0.00052, 0.00995, -0.01949, 0.01862, -0.00997, 0.00285, -0.00034),
    2: (49.58, -0.0883, 0.1962, -0.2367, 0.1942, -0.1163, 0.05004, -0.01443, 0.00245, -0.00019),
    3: (-20.94, -0.1338, 0.3086, -0.306, 0.1515, -0.03769, 0.02209, -0.02281, 0.01016, -0.00157),
    4: (-2.631, -0.06285, 0.2463, -0.2784, 0.3201, -0.4175, 0.3815, -0.1299, -0.03522, 0.02604),
    5: (-24.24, -0.25, 1.509, -4.157, 7.618, -9.462, 7.743, -4.006, 1.197, -0.159),
    6: (-24.64, -0.06927, 1.092, -2.64, 4.017, -3.935, 2.392, -0.8588, 0.1687, -0.01504),
    7: (-15.56, 0.09229, -0.3215, 0.6382, -0.9447, 0.944, -0.583, 0.2094, -0.03964, 0.00302),
    8: (-4.22, 0.4821, -1.424, 2.144, -2.091, 1.358, -0.5723, 0.1486, -0.02141, 0.0013),
    9: (-1.889, 0.6154, -1.822, 2.723, -2.458, 1.428, -0.5373, 0.1268, -0.01709, 0.001),
    10: (-0.61, 0.03557, -0.09998, 0.06779, 0.03331, -0.07047, 0.04176, -0.01246, 0.00191, -0.00012),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.822, 0.984, 1.54),  # 1
    (-115.688, 0.137, None),
    (3.556, 0.24, 1.66),
    (1.779, 2.024, None),
    (-1.712, 0.26, 1.54),  # 5
    (-1.803, 0.605, None),
    (-1.757, 0.527, 1.66),
    (-1.331, 0.164, None),
    (-1.16, 0.639, 1.54),
    (-2.904, 0.365, None),  # 10
    (0.0, 0.11, None),
    (0.0, 0.345, None),  # 12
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
