"""Camera lens, 6 elements, 14.31 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.747, 0.0001159, 3.424e-07, 1.676e-08, -7.124e-10, -1.838e-12),
    6: (0.0, -0.0001285, 1.061e-08, -3.409e-08, 1.263e-09, 0.0),
    12: (0.0, -6.106e-05, -3.633e-07, -2.844e-09, -6.295e-11, -1.212e-14),
    13: (-0.235, 7.658e-05, 8.896e-09, 5.568e-09, -1.874e-11, -9.4e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.231, 1.186, 1.42),  # 1
    (6.937, 2.949, None),
    (13.103, 1.531, 1.93),
    (21.037, 3.326, None),
    (0.0, 2.453, None),  # 5
    (-13.204, 0.984, 1.73),
    (946.675, 0.268, None),
    (65.268, 3.886, 1.92),
    (-11.9, 1.377, None),
    (-7.528, 1.35, 1.85),  # 10
    (-11.376, 0.298, None),
    (-33.001, 5.046, 1.55),
    (-8.53, 20.228, None),  # 13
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
