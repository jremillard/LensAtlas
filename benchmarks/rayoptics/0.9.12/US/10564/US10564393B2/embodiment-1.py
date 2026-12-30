"""Infrared lens, 4 elements, 2.52 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.9854, 0.051703, 0.029749, -0.26234, 0.83016, -1.326, 0.67208),
    3: (-58.734, 0.11583, -0.40107, 1.2453, -3.028, 2.4666, 0.10341),
    5: (-187.33, -0.23906, -0.16786, 0.15452, -1.8671, 3.3053, -3.6288),
    6: (-2.306, -0.16839, 0.076889, -0.48132, 0.76365, -0.69186, 0.25833),
    7: (0.37357, 0.036741, -0.083929, -0.10778, 0.58965, -0.46881, 0.11719),
    8: (-1.0406, 0.18256, -0.26664, 0.13605, -0.0053917, 0.010448, -0.0070375),
    9: (-13.743, 0.045416, -0.21488, 0.21163, -0.10522, 0.025824, -0.0024802),
    10: (-4.3031, -0.080305, 0.014138, 0.0071845, -0.0053835, 0.0011975, -9.1525e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.769, 0.381, 1.6127),
    (3.934, 0.081, None),
    (0.0, 0.418, None),
    (-9.761, 0.445, 1.6127),  # 5
    (-4.927, 0.266, None),
    (-1.513, 0.732, 1.6127),
    (-0.799, 0.032, None),
    (1.521, 0.455, 1.6127),
    (0.727, 0.638, None),  # 10
    (0.0, 0.3, 1.517),
    (0.0, 0.4, None),  # 12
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
