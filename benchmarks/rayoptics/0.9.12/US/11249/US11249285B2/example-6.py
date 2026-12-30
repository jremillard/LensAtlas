"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (1.48513, 0.000841675, -1.49256e-05, -9.06009e-07, 2.17199e-07),
    7: (-22.83279, 0.00160789, 3.82592e-05, -8.14326e-06, 7.33927e-07),
    10: (-2.30459, -0.000333815, 1.72409e-06, -1.6852e-06, -6.31141e-08),
    11: (-0.74771, -0.000141737, -4.05869e-05, 2.94111e-06, -2.53797e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.959, 3.5, 1.8061),  # 1
    (3.168, 2.49, None),
    (-4.79, 1.48, 1.804),
    (-6.607, 0.1, None),
    (0.0, 1.26, None),  # 5
    (8.799, 1.8, 1.60311),
    (15.688, 0.3, None),
    (11.925, 1.29, 1.95906),
    (7.154, 0.23, None),
    (7.17, 3.41, 1.618),  # 10
    (-6.34, 9.69, None),
    (0.0, 0.4, 1.51633),
    (0.0, 0.12, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
