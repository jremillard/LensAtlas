"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0307, 0.000717, 0.00038, -0.000117, 5.03e-05, -4.33e-06, 6.06e-07),
    2: (10.0, -0.0127, 0.00905, -0.00251, 0.000259, 2.17e-05, -5.12e-06),
    3: (0.974, -0.0384, 0.0186, -0.00483, 0.000512, -1.7e-06, -1.59e-06),
    4: (0.378, -0.0292, 0.0144, -0.00334, 0.000405, -1.44e-06, 6.94e-06),
    5: (-1.0, -0.0219, -9.58e-05, 0.000123, -1.1e-05, 7.85e-06, -1.43e-06),
    6: (-90.0, -0.0144, -0.000615, 7.53e-05, 2.04e-05, 3.99e-06, -5.75e-07),
    7: (-1.0, -0.00901, 0.00129, -0.00103, 0.000237, -2.02e-05, 5.17e-07),
    8: (-3.87, -0.0186, 0.00385, -0.000717, 6.61e-05, -5.13e-07, -1.61e-07),
    9: (29.0, -0.0154, 0.00125, -2.53e-05, -2.72e-06, 2.99e-07, -8.92e-09),
    10: (-1.0, -0.00129, -0.000144, -1.02e-06, 7.73e-08, 5.39e-09, 1.93e-10),
    11: (-1.0, 0.00229, 8.65e-05, -2.72e-06, -6.62e-08, 1.86e-09, 4.95e-11),
    12: (-8.19, -0.00977, 0.00116, -0.000127, 9.4e-06, -3.56e-07, 5.17e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.784, 1.209, 1.531),  # 1
    (44.569, 0.165, None),
    (6.848, 0.4, 1.651),
    (3.391, 1.176, None),
    (18.892, 0.591, 1.636),  # 5
    (11.886, 0.416, None),
    (-200.467, 1.717, 1.531),
    (-2.116, 0.229, None),
    (-25.448, 0.5, 1.531),
    (-300.0, 0.249, None),  # 10
    (-9.003, 0.5, 1.544),
    (2.772, 0.6, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.549, None),  # 14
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
