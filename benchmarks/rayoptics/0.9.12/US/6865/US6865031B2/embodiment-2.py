"""Camera lens, 6 elements, 10 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4096, -0.00011475, 1.9874e-05, -2.1131e-06, 7.4768e-08),
    11: (-225.6, 0.00023035, -4.3102e-07, -9.076e-11, -3.3782e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.08, 1.27, 1.58313),  # 1
    (4.402, 0.89, None),
    (6.819, 2.16, 1.883),
    (24.087, 2.4, None),
    (0.0, 2.21, None),  # 5
    (0.0, 0.7, None),
    (-5.069, 0.7, 1.92286),
    (-22.578, 2.95, 1.883),
    (-6.26, 0.13, None),
    (11.375, 2.8, 1.6935),  # 10
    (-80.314, 2.53, None),
    (0.0, 2.8, 1.51633),
    (0.0, 5.426819, None),  # 13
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
