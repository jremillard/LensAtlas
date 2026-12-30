"""Camera lens, 8 elements, 1.26 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.063  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-78.023, 0.000372, 7.56e-05, -8.14e-07, -2.17e-07, 6.6e-09, 1.53e-10, -5.31e-12),
    4: (-0.262, -0.00353, 0.000932, -7.58e-05, -8.15e-05, 2.18e-05, 1.68e-06, -4.53e-07),
    5: (-0.7, 0.00111, 0.000446, 5.64e-05, 7.57e-07, -2.3e-06, -3.35e-07, 0.0),
    6: (0.864, 0.0138, -0.000455, 0.00113, -0.000341, 3.12e-05, -3.49e-06, 0.0),
    10: (0.665, 0.0025, -0.0013, 0.00322, -0.00179, 0.000483, -7.32e-05, 0.0),
    11: (-11.248, -0.00332, 0.00104, 0.00133, -0.000334, 0.000645, -0.000258, 0.0),
    15: (0.246, -0.0097, 0.00187, -0.000183, 2.87e-05, -9.54e-06, 1.26e-06, -5.63e-08),
    16: (-3.296, 0.00232, 0.000848, 0.000119, 3.19e-05, -1.27e-05, 3.16e-07, 5.62e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.84, 2.27, 1.95),  # 1
    (6.61, 3.4, None),
    (40.018, 0.55, 1.59),
    (2.366, 1.79, None),
    (-3.91, 0.5, 1.62),  # 5
    (3.265, 0.39, None),
    (5.1, 3.15, 1.85),
    (-11.87, 0.08, None),
    (0.0, 0.02, None),
    (3.165, 1.31, 1.5),  # 10
    (-4.954, 0.1, None),
    (3.72, 1.76, 1.5),
    (-2.05, 0.5, 1.85),
    (4.62, 0.28, None),
    (3.667, 1.43, 1.8),  # 15
    (-7.154, 0.1, None),
    (0.0, 0.5, 1.52),
    (0.0, 1.377, None),  # 18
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
