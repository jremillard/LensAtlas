"""Camera lens, 6 elements, 16.57 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-7.92, 0.00237, -0.000279, 7.69e-05, -1.44e-05, 1.73e-06, -1.33e-07, 6.24e-09, -1.63e-10, 1.82e-12),
    3: (4.28, 0.000679, -0.000359, 0.00014, -3.18e-05, 4.56e-06, -4.12e-07, 2.28e-08, -6.98e-10, 9.06e-12),
    7: (0.919, -0.000312, -0.000225, -0.000339, 0.000262, -0.000104, 2.41e-05, -3.35e-06, 2.58e-07, -8.62e-09),
    8: (0.553, 0.00923, -0.00448, 0.00222, -0.000892, 0.000257, -4.93e-05, 5.96e-06, -4.08e-07, 1.2e-08),
    9: (2.37, -0.00022, 0.000195, 2.69e-05, -4.24e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.63, -0.00749, -0.0021, 0.00802, -0.00716, 0.00358, -0.00108, 0.000196, -1.97e-05, 8.42e-07),
    11: (44.2, -0.00374, 2.98e-05, 0.000207, -4.91e-05, -3.34e-06, 3.65e-07, 6.74e-17, 5.7e-19, 2.55e-21),
    12: (22.1, 0.00415, 7.5e-05, -0.000131, -1.39e-05, 4.89e-07, 1.12e-07, -1.66e-09, -5.84e-19, -1.73e-20),
    13: (99.0, 0.00331, 0.00203, -0.00107, 0.000109, 1.61e-05, -4.33e-06, 3.69e-07, -1.42e-08, 2.11e-10),
    14: (-1.82, 0.0061, 0.000146, -0.000711, 0.000191, -3.89e-05, 6.75e-06, -7.2e-07, 3.9e-08, -8.21e-10),
    15: (0.0, -0.005, -0.00126, 3.3e-06, 8.26e-06, -5.86e-07, 0.0, 0.0, 0.0, 0.0),
    16: (3.43, -0.0138, 0.00068, -4.37e-05, 5.27e-07, 6.47e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (8.313, 1.3, 1.536),
    (12.008, 1.15, None),
    (0.0, 3.2, 1.931),
    (0.0, 3.2, 1.931),  # 5
    (0.0, 3.3, None),
    (4.052, 1.899, 1.536),
    (-9.769, 0.151, None),
    (-9.434, 1.173, 1.619),
    (3.709, 0.875, None),  # 10
    (-18.185, 0.4, 1.546),
    (-19.81, 0.1, None),
    (459.492, 1.131, 1.667),
    (-4.932, 0.382, None),
    (-25.723, 0.789, 1.644),  # 15
    (10.019, 4.3, None),
    (0.0, 0.11, 1.518),
    (0.0, 1.739, None),  # 18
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
