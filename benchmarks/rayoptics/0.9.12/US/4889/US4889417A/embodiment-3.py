"""Projection lens, 3 elements, 171.4 mm, f/1.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.52063e-08, 6.10409e-12, -7.23907e-16, 2.29701e-20),
    6: (24.3864, 5.87217e-08, -9.53659e-13, 3.85776e-16, 1.60642e-21),
    7: (-1.01116, -1.15013e-07, 7.30633e-12, 4.74749e-16, 4.30875e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 4.0, 1.49305),  # 1
    (0.0, 162.0, None),
    (215.561, 27.0, 1.51841),
    (-452.921, 0.5, None),
    (427.707, 14.0, 1.49305),  # 5
    (-503.891, 177.0, None),
    (-87.458, 4.0, 1.49305),
    (0.0, 4.99, None),
    (0.0, 10.0, 1.54),
    (0.0, 0.02304417, None),  # 10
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
