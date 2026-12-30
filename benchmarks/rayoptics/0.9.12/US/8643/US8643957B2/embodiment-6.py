"""Miniature camera lens, 6 elements, 3.14 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.504, -0.0057619, 0.249, -1.144, 1.157, 2.0282, -3.6199),
    3: (0.61588, -0.049819, -0.034447, 0.37188, -1.2682, 0.66948, -0.34242),
    4: (-1.0, -0.15825, 0.5431, -1.1755, 1.1051, 0.014439, -1.9141),
    5: (-1.0, -0.26246, 0.37353, -0.28159, 0.00431, -0.27815, 0.11117),
    6: (-13.472, -0.19123, -0.02662, 0.095638, -0.14145, -0.11048, 0.12588),
    7: (1.0, -0.04272, -0.17326, 0.041009, -0.0053248, 0.0032409, 0.0023096),
    8: (-1.728, 0.35773, -0.88051, 1.1299, -0.92787, 0.59347, -0.19935),
    9: (-3.1098, 0.13623, -0.27263, 0.33128, -0.24293, 0.12987, -0.032818),
    10: (0.5813, -0.16078, 0.16178, -0.094729, 0.014923, 0.00096506, -0.00019584),
    11: (-5.5425, -0.072622, -0.0088509, 0.10505, -0.085653, 0.026145, -0.0026385),
    12: (-24.635, -0.1357, 0.034682, -0.0058503, 0.0006779, 0.00021275, -4.7343e-05),
    13: (-4.5089, -0.080109, 0.02447, -0.0062542, 0.0011022, -0.00012116, 6.0335e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.074, None),  # 1
    (2.306, 0.421, 1.592),
    (10.256, 0.1, None),
    (9.118, 0.213, 1.64),
    (4.961, 0.168, None),  # 5
    (3.789, 0.494, 1.544),
    (-11.438, 0.32, None),
    (-0.789, 0.211, 1.64),
    (-1.394, 0.065, None),
    (4.941, 0.806, 1.544),  # 10
    (-1.022, 0.086, None),
    (2.508, 0.427, 1.535),
    (0.723, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.2, None),  # 15
    (0.0, 0.2, 1.517),
    (0.0, 0.274, None),  # 17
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
