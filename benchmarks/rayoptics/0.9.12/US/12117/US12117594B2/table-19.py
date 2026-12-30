"""Miniature camera lens, 7 elements, 6.44 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.02, 0.0128, -0.000598, 0.000839, -0.000953, 0.000683, -0.000281, 6.6e-05, -8.22e-06, 4.13e-07),
    2: (-28.5, -0.00751, 0.00346, 0.00144, -0.00322, 0.00235, -0.000945, 0.000215, -2.51e-05, 1.11e-06),
    3: (-23.5, -0.0268, 0.012, -0.00381, 0.00163, -0.00137, 0.000961, -0.000399, 8.8e-05, -7.89e-06),
    4: (-7.95, -0.0185, 0.00785, 7.35e-05, -0.00465, 0.00605, -0.00441, 0.0019, -0.00045, 4.54e-05),
    5: (-32.3, -0.0146, 1.46e-05, -0.00536, 0.0021, 0.00214, -0.00331, 0.00185, -0.000499, 5.42e-05),
    6: (71.4, -0.0194, -0.000842, 0.00195, -0.00815, 0.00849, -0.00444, 0.00132, -0.000215, 1.51e-05),
    7: (57.0, -0.044, 0.0165, -0.0112, 0.00246, 0.000394, 0.000183, -0.000255, 6.56e-05, -5.19e-06),
    8: (98.0, -0.0517, 0.0265, -0.00927, -0.00262, 0.0035, -0.00126, 0.00022, -1.91e-05, 6.67e-07),
    9: (97.2, -0.0435, 0.0287, -0.00205, -0.00739, 0.00424, -0.00111, 0.000158, -1.19e-05, 3.73e-07),
    10: (-2.76, 0.0108, -0.00895, 0.00655, -0.00334, 0.000931, -0.000146, 1.36e-05, -7.44e-07, 1.91e-08),
    11: (98.0, 0.0596, -0.0284, 0.00793, -0.00199, 0.000407, -5.81e-05, 5.19e-06, -2.6e-07, 5.55e-09),
    12: (8.31, 0.0338, -0.0138, 0.00222, -0.000188, 2.23e-06, 1.29e-06, -1.39e-07, 6.25e-09, -1.08e-10),
    13: (-34.4, -0.0409, 0.00747, -0.00131, 0.000225, -2.74e-05, 2.09e-06, -9.56e-08, 2.42e-09, -2.6e-11),
    14: (-4.8, -0.0322, 0.00752, -0.00149, 0.000205, -1.79e-05, 9.78e-07, -3.26e-08, 6.08e-10, -4.89e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.1813, 0.945, 1.55),  # 1
    (19.2908, 0.241, None),
    (6.585, 0.3057, 1.67),
    (4.0201, 0.5045, None),
    (26.8667, 0.6936, 1.54),  # 5
    (-19.5761, 0.4152, None),
    (-15.8433, 0.5154, 1.67),
    (73.6629, 0.3889, None),
    (-25.3085, 0.9995, 1.55),
    (-2.4882, 0.102, None),  # 10
    (-57.6425, 0.8792, 1.54),
    (12.0848, 0.7209, None),
    (5.0982, 0.6, 1.54),
    (1.8554, 0.5369, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.542, None),  # 16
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
