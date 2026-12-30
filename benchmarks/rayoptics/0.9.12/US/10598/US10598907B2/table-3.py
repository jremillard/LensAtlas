"""Miniature camera lens, 7 elements, 1.34 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.068  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.00802, -0.000729, 3.02e-05, -6.57e-08, -5.02e-08, 1.56e-09),
    4: (0.0, 0.0108, -0.00116, 0.00158, -0.000743, 0.000177, -2.11e-05),
    8: (0.0, 0.00374, 0.000205, -0.000932, 0.000134, 0.0, 0.0),
    9: (0.0, 0.0133, -0.000296, -0.000131, -0.0001, 1.74e-05, 0.0),
    13: (0.0, 0.00869, -0.000965, -7.23e-05, -8.1e-07, 9.25e-07, 0.0),
    14: (0.0, 0.0107, 2.98e-06, -0.000479, 5.9e-05, -2.13e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.7, 0.7, 1.88),  # 1
    (4.3, 2.51, None),
    (-25.7, 0.88, 1.52),
    (2.19, 1.61, None),
    (0.0, 2.92, 1.92),  # 5
    (-6.19, 0.79, None),
    (0.0, 1.29, None),
    (-17.58, 1.06, 1.52),
    (-3.12, 0.1, None),
    (20.1, 0.65, 1.92),  # 10
    (3.0, 2.99, 1.77),
    (-4.91, 0.1, None),
    (-11.23, 1.9, 1.52),
    (-7.15, 0.1, None),
    (0.0, 0.21, 1.51),  # 15
    (0.0, 1.27, None),
    (0.0, 0.4, 1.51),
    (0.0, 0.13, None),  # 18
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
