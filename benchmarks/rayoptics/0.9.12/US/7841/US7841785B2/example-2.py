"""Miniature camera lens, 4 elements, 2.918 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0109, -0.005, 0.0904, -0.175, -0.306, -0.132, 5.97, -7.17, 5.0, -0.00689),
    4: (4.09, 0.101, 0.225, 0.00125, 3.27, -3.52, 0.275, -0.88, -48.4, -27.0),
    5: (-370.0, -0.16, -0.0194, -0.0297, -0.0692, -0.0981, 0.0333, 0.363, 0.0, 0.0),
    8: (99.3, -0.0549, -0.0407, -0.00886, 0.00103, 0.00144, -9.4e-05, -0.00115, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.893, 0.361, 1.5305),  # 1
    (0.0, 0.302, 1.4997),
    (0.0, 0.159, 1.5834),
    (1.459, 0.508, None),
    (9.342, 0.187, 1.5305),  # 5
    (0.0, 0.411, 1.4997),
    (0.0, 0.441, 1.5305),
    (17.669, 0.809, None),  # 8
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
