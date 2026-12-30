"""Camera lens, 6 elements, 17 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.77837, -0.000741054, -0.000138728, -1.5e-05, -2e-06, -1.20325e-07, -7.04244e-09, -4.68407e-11, 1.14739e-11, -1.35278e-11),
    2: (-7.42316, -0.000143943, -7.6e-05, -1.1e-05, -1e-06, -1.01525e-07, -1.86514e-08, -2.4362e-09, -1.01266e-11, 4.16332e-11),
    3: (1.95804, 0.000203459, 0.000151322, 1.3e-05, 2.77363e-07, -9.87924e-08, -1.44763e-08, -1.54399e-09, -2.4643e-10, -6.49894e-11),
    4: (-2.10761, -0.000540313, -0.000196347, -2.3e-05, -1e-06, -1.06934e-07, 2.13027e-10, 9.59884e-10, 8.65875e-11, -9.86239e-11),
    5: (0.132898, -0.000490757, 4e-05, 1e-05, 1e-06, 8.694e-08, -4.38301e-09, 1.18336e-10, 2.16965e-10, 3.67232e-10),
    6: (-2.04301, 0.000789561, 0.000270949, 4.4e-05, 3e-06, -2.74872e-08, 2.22966e-08, 6.03234e-09, 2.24336e-09, 5.25135e-10),
    9: (-19.6111, 0.00387679, 5.8e-05, -3.7e-05, -4e-06, 3.24882e-07, 3.55549e-07, 7.6603e-08, 7.14866e-09, -2.67024e-09),
    10: (-12.7127, 0.00303797, -0.000751293, -9.6e-05, 1.6e-05, 4e-06, 1.36732e-07, -6.58587e-08, -5.51034e-09, 7.18658e-09),
    11: (4.41264, -0.0161124, -0.000877713, 0.000304283, 1.8e-05, 4e-06, 2e-06, 3.41403e-07, 7.12623e-09, -1.91112e-08),
    12: (-15.0746, -0.0186544, 0.00253006, -0.000155907, -2.74488e-06, 1.96635e-06, 2.18286e-07, 4.53269e-09, -2.28886e-09, -7.06925e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.5371, 1.1532, 1.535),  # 1
    (9.5091, 0.5, None),
    (8.5486, 0.5, 1.535),
    (6.8843, 0.9298, None),
    (8.3255, 1.0764, 1.535),  # 5
    (-4.8617, 0.2, None),
    (-5.0284, 2.0, 1.847),
    (-11.6864, 0.6313, None),
    (-5.8853, 1.0, 1.661),
    (-5.1216, 0.9362, None),  # 10
    (-5.3356, 1.0, 1.535),
    (7.7336, 4.3722, None),
    (0.0, 0.11, 1.517),
    (0.0, 1.0906, None),  # 14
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
