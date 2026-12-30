"""Miniature camera lens, 6 elements, 3.89 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.21156, 0.0184, -0.10375, 0.4584, -1.106, 1.432, -0.9595, 0.23674),
    4: (19.788, -0.13383, 0.33723, -1.4023, 4.3185, -7.9438, 7.5364, -2.8762),
    5: (199.6, -0.18482, 0.3501, -0.29659, 0.36527, -1.1238, 1.7295, -0.90914),
    6: (-23.973, -0.010924, 0.34261, -0.95442, 3.0474, -5.9281, 6.0047, -2.2048),
    7: (-200.05, -0.16042, -0.082262, 0.11973, -0.46005, 1.1688, -1.8692, 1.3536),
    8: (9.1747, -0.084133, 0.050657, -0.48933, 1.2412, -1.5349, 0.94097, -0.19431),
    9: (-3.8672, 0.053042, -0.31856, 0.55836, -0.29469, -0.061208, 0.11252, -0.032462),
    10: (-0.82613, 0.067135, -0.070244, 0.12369, -0.036117, -0.0105, 0.0038368, 4.5103e-06),
    11: (-10.42, -0.085886, -0.064647, 0.091343, -0.068859, 0.021715, -0.0013719, -0.00025702),
    12: (-9.6324, 0.0073665, -0.1931, 0.19947, -0.13122, 0.051044, -0.010271, 0.00082595),
    13: (-0.039509, 0.1027, -0.2258, 0.16222, -0.054691, 0.0099585, -0.00095224, 3.7866e-05),
    14: (-1293.6, 0.027623, -0.11711, 0.08444, -0.029048, 0.0052326, -0.00047377, 1.7037e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, None),  # 1
    (0.0, -0.3, None),
    (1.421, 0.629, 1.544),
    (8.8, 0.105, None),
    (13.326, 0.239, 1.651),  # 5
    (3.196, 0.324, None),
    (56.461, 0.375, 1.544),
    (-4.757, 0.342, None),
    (-0.933, 0.302, 1.651),
    (-1.287, 0.054, None),  # 10
    (1.594, 0.496, 1.544),
    (3.509, 0.402, None),
    (-2.437, 0.352, 1.535),
    (-531.535, 0.307, None),
    (0.0, 0.3, 1.517),  # 15
    (0.0, 0.35, None),  # 16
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
