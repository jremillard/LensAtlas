"""Small fast projection lens f/1.1, 4.6 mm, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.2342, -0.001234, -0.0006121, 7.252e-05, -5.481e-06, -1.399e-06, 0.0),
    2: (-4.997, 0.00352, -0.0006229, 0.0001151, 2.206e-06, -1.86e-08, 0.0),
    3: (-0.1117, -0.01102, 0.01854, -0.001102, -2.235e-05, 1.105e-05, 0.0),
    4: (-4.539, -0.06495, 0.02393, -0.0007746, -0.0007474, 0.0001484, -1.317e-06),
    5: (1.011, -0.008386, 0.001855, -0.0002023, -8.22e-05, 1.37e-05, -5.206e-07),
    6: (0.2797, -0.03215, 0.00915, -0.001743, 0.0001299, -1.892e-06, -1.286e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.742, 1.304, 1.545),  # 1
    (21.483, 1.598, None),
    (-1.965, 0.658, 1.636),
    (-1.843, 0.058, None),
    (5.67, 1.765, 1.636),  # 5
    (5.217, 0.553, None),
    (0.0, 0.7, 1.516),
    (0.0, 0.2, None),  # 8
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
out["image"] = focus(lens)
print(json.dumps(out))
