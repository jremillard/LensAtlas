"""Miniature camera lens, 6 elements, 5.2 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-86.1567, -0.00092223, 4.19663e-05),
    2: (-0.930223, 0.00719408, 0.000636185),
    3: (3.54414, 0.00281499, 0.000234019),
    4: (-3.53906, 0.00143935, 0.000107092),
    5: (3.15676, 0.00179932, -0.000965503),
    6: (49.6423, 0.00109416, -0.000797966),
    8: (-3.06847, -0.00015133, 0.000384651),
    9: (9.75797, -0.000328928, 0.000550566),
    10: (-11.0481, 0.000290917, 0.000526599),
    11: (17.265, -0.00408824, 0.000911055),
    12: (-73.5482, -0.0154275, 0.000385072),
    13: (7.43385, -0.0107701, 0.000492519),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (40.382, 1.3, 1.62041),  # 1
    (2.411, 2.67, None),
    (6.203, 1.4, 1.5924),
    (-11.433, 0.5, None),
    (-62.116, 0.8, 1.80518),  # 5
    (15.255, 0.1, None),
    (0.0, 0.1, None),
    (6.018, 1.2, 1.64),
    (-12.756, 3.48, None),
    (9.928, 1.8, 1.5924),  # 10
    (-11.658, 0.5, None),
    (-28.136, 1.0, 1.84666),
    (8.934, 3.061437, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
