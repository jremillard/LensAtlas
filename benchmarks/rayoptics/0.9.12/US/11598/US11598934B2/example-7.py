"""Miniature camera lens, 7 elements, 6.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0727, 0.000438, 0.002419, -0.00485, 0.006258, -0.00494, 0.002425, -0.00072, 0.000121, -8.7e-06),
    3: (2.4251, -0.00503, 0.014999, -0.01634, 0.009305, -0.00184, -0.00086, 0.000636, -0.00015, 1.31e-05),
    4: (-1.0, -0.01917, 0.019753, -0.02058, 0.014465, -0.0062, 0.001585, -0.0002, 2.91e-06, 1.07e-06),
    5: (0.4475, -0.01715, 0.015291, -0.0212, 0.021613, -0.01384, 0.005619, -0.00138, 0.000183, -1e-05),
    6: (-0.6542, 0.008038, 0.002473, 0.000895, -0.00268, 0.003386, -0.0023, 0.000944, -0.00022, 2.18e-05),
    7: (34.8598, 1.46e-05, 0.001331, 0.002887, -0.01083, 0.016996, -0.01439, 0.006957, -0.0018, 0.000196),
    8: (-12.7016, -0.02833, 0.014076, -0.03831, 0.056792, -0.05675, 0.036327, -0.01436, 0.003183, -0.0003),
    9: (-99.0, -0.03312, 0.017313, -0.023, 0.021127, -0.01393, 0.006112, -0.00168, 0.000261, -1.7e-05),
    10: (-0.9351, -0.04264, 0.013966, -0.00502, 0.001456, -0.00055, 0.000184, -4.1e-05, 5.15e-06, -2.6e-07),
    11: (-11.3612, -0.03613, 0.009352, -0.00134, -0.00023, 0.000148, -3.4e-05, 4.27e-06, -2.9e-07, 8.25e-09),
    12: (-13.9582, -0.00106, -0.00251, 0.000839, -0.0002, 2.68e-05, -2e-06, 7.92e-08, -1.5e-09, 1.01e-11),
    13: (-12.8848, 0.012618, -0.00561, 0.001589, -0.00031, 3.69e-05, -2.7e-06, 1.19e-07, -2.9e-09, 2.95e-11),
    14: (-1.0594, -0.01898, 0.004308, -0.00031, 3.87e-06, 8.99e-07, -6.9e-08, 2.33e-09, -4e-11, 2.75e-13),
    15: (-15.8194, -0.01536, 0.003067, -0.00043, 4.01e-05, -2.5e-06, 1.05e-07, -2.7e-09, 3.91e-11, -2.4e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7269, None),  # 1
    (2.4685, 0.8313, 1.55),
    (6.3066, 0.0398, None),
    (4.4081, 0.28, 1.67),
    (2.9013, 0.2032, None),  # 5
    (4.8679, 0.4495, 1.55),
    (11.0205, 0.6069, None),
    (-20.7428, 0.43, 1.67),
    (-83.3184, 0.4459, None),
    (7.2673, 0.47, 1.65),  # 10
    (7.2132, 0.7556, None),
    (7.0473, 1.1369, 1.55),
    (-5.7804, 0.569, None),
    (-4.6501, 0.64, 1.54),
    (3.8977, 0.3117, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5203, None),  # 17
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
