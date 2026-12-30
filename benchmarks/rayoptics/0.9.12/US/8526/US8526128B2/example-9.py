"""Camera lens, 9 elements, 20.3 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.395, -4.702e-05, 7.378e-07, -4.847e-08, 8.724e-10, -7.929e-12, 0.0, 0.0, 0.0),
    16: (0.0, 7.896e-05, -1.45e-06, 7.39e-08, -1.951e-09, 3.221e-11, -3.238e-13, 1.815e-15, -4.343e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.42, 0.9, 1.6188),  # 1
    (10.31, 4.8, None),
    (-19.37, 0.8, 1.497),
    (1198.3, 0.1, None),
    (25.45, 3.5, 1.883),  # 5
    (-15.48, 0.8, 1.8467),
    (-50.44, 1.8, None),
    (0.0, 4.39, None),
    (21.94, 4.1, 1.883),
    (-15.09, 0.8, 1.5814),  # 10
    (24.97, 3.6, None),
    (-12.79, 0.8, 1.8467),
    (62.89, 3.5, 1.883),
    (-21.04, 0.1, None),
    (-95.87, 2.1, 1.854),  # 15
    (-26.38, 13.94, None),
    (0.0, 2.5, 1.5168),
    (0.0, 0.47674, None),  # 18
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
