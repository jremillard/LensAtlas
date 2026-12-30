"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.008429, -5.04034e-07, 2.12374e-09, -3.7809e-12, -1.19472e-13),
    4: (-0.016752, -1.53051e-06, -7.31268e-09, -3.14188e-12, 6.02591e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.088, 7.415, 1.816),  # 1
    (98.79, 2.717, 1.84666),
    (36.594, 0.224, None),
    (14.544, 2.322, 1.84666),
    (10.315, 10.12, None),  # 5
    (-8.538, 1.952, 1.84666),
    (-10.891, 0.245, None),
    (-90.225, 2.136, 1.84666),
    (150.464, 5.473, 1.816),
    (-20.38, 27.071, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.132629, None),  # 12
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
