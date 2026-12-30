"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00124453, -5.33709e-05, -7.01251e-06, 0.0),
    7: (0.0, -0.00137552, -8.95013e-05, -1.04995e-06, 0.0),
    10: (-1.53582, 0.00113863, -6.70883e-05, 7.97516e-07, 1.40271e-07),
    11: (1.0, 0.00148221, -1.95814e-06, -2.08877e-06, 1.8425e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.813, 1.2, 1.51633),  # 1
    (3.299, 2.66, None),
    (-4.561, 4.18, 1.804),
    (-6.58, 0.2, None),
    (0.0, 0.1, None),  # 5
    (14.328, 2.2, 1.603),
    (-23.391, 0.5, None),
    (10.22, 2.46, 1.95906),
    (5.239, 0.1, None),
    (5.054, 3.04, 1.48749),  # 10
    (-7.832, 6.85, None),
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
