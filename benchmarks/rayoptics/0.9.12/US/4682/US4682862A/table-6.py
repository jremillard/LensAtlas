"""Projection lens for a television tube, 52.316 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.415e-06, -7.08e-09, -4.775e-12, 3.735e-15, 5.048e-18, -2.692e-21),
    2: (0.0, -6.248e-06, -7.671e-09, 2.534e-12, 6.306e-15, 1.267e-18, -5.136e-21),
    3: (0.0, 5.296e-06, -2.697e-10, -9.926e-13, -8.221e-16, 3.187e-19, 4.292e-22),
    4: (-1.0, 7.332e-06, 1.898e-09, -3.766e-12, -4.147e-15, -3.303e-19, 6.676e-21),
    7: (0.0, -3.003e-06, 5.538e-09, -2.06e-11, 1.968e-14, 6.235e-17, -6.921e-20),
    8: (0.01, 6.215e-07, 4.076e-09, -1.625e-12, 2.7e-15, 1.292e-17, 6.352e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (48.829, 7.0, 1.492),  # 1
    (116.974, 4.477, None),
    (-46.309, 6.0, 1.492),
    (-75.814, 0.531, None),
    (49.712, 13.956, 1.589),  # 5
    (-92.068, 13.438, None),
    (-152.677, 7.0, 1.492),
    (-50.458, 16.088, None),
    (-26.7, 4.0, 1.517),
    (-42.5, 1.94, 1.412),  # 10
    (0.0, 12.7, 1.527),
    (-350.0, 0.0, None),  # 12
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
