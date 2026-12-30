"""Miniature camera lens, 5 elements, 3.12 mm, f/2.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.011, 0.05821, -0.12133, 1.8615, -16.409, 82.815, -249.54, 442.18, -425.46, 171.56),
    2: (-24.3347, -0.0028978, -0.3781, 2.6847, -16.616, 61.74, -143.99, 204.29, -161.59, 54.989),
    3: (53.1732, -0.21669, 0.66102, -5.8092, 26.03, -77.379, 148.74, -179.35, 124.04, -37.011),
    4: (-53.1243, -0.19807, 0.49007, -0.3314, -3.3607, 13.101, -23.571, 23.725, -12.794, 2.8942),
    5: (-0.2579, -0.46177, 0.97275, -1.1317, 0.0090917, 2.283, -3.865, 3.1857, -1.3714, 0.24728),
    6: (-80.3934, -0.14094, -0.051471, 0.40703, -0.70451, 0.59805, -0.27593, 0.094117, -0.050913, 0.017741),
    7: (30.8484, -0.020486, -0.083363, -0.18872, 0.67468, -0.99431, 0.93449, -0.59237, 0.22262, -0.035727),
    8: (-4.9497, -0.2947, 0.61506, -1.3361, 1.8737, -1.6596, 0.93945, -0.32547, 0.062288, -0.0050271),
    9: (17.2695, -0.10645, -0.213, 0.34154, -0.18433, -0.00093797, 0.058784, -0.037555, 0.012537, -0.0025383),
    10: (-4.7244, -0.10963, 0.028183, 0.025745, -0.031543, 0.015572, -0.0039964, 0.00037302, 7.8562e-05, -3.0105e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6382, 0.5429, 1.55),  # 1
    (4.2734, 0.2729, None),
    (22.9364, 0.2277, 1.67),
    (3.3102, 0.0504, None),
    (2.7651, 0.419, 1.55),  # 5
    (7.7783, 0.3761, None),
    (-10.7658, 0.7902, 1.55),
    (-0.7224, 0.0996, None),
    (11.1402, 0.4007, 1.54),
    (0.648, 0.5051, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.4944, None),  # 12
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
