"""Miniature camera lens, 4 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.163, -0.000637, 0.0181, -0.00884, -0.0172, 0.0229, -0.00749, 0.0),
    2: (0.0, -0.0388, 0.0526, -0.051, -0.065, 0.15, -0.0788, 0.0),
    4: (0.0, 0.0397, 0.00728, -0.0102, 0.00122, -0.00628, 0.000521, 0.0),
    5: (0.0, 0.0833, 0.0205, -0.0266, 0.0381, -0.0397, 0.0163, 0.0),
    6: (12.6, -0.012, -0.00113, -0.00268, 0.00189, -0.00121, 0.000417, -5.98e-05),
    7: (-2.72, -0.024, -0.00117, -0.00116, 0.000981, -0.000442, 7.66e-05, -4.04e-06),
    8: (-0.883, -0.0452, -0.0018, 0.00579, -0.00182, 0.000285, -2.25e-05, 7.02e-07),
    9: (0.204, -0.0424, 0.0064, -0.000665, 4.06e-05, -1.54e-06, 7.04e-09, 1.78e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.96, 0.839, 1.54),  # 1
    (9.385, 0.0, None),
    (0.0, 0.099, None),
    (-6.697, 0.25, 1.64),
    (-101.22, 1.292, None),  # 5
    (-9.477, 0.943, 1.54),
    (-2.286, 1.319, None),
    (-2.902, 0.312, 1.54),
    (6.532, 0.184, None),
    (0.0, 0.21, 1.5168),  # 10
    (0.0, 0.57, None),  # 11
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
