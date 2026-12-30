"""Reproduction lens, 5 elements, 81.503 mm, f/4.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.47345, 2.37697e-06, 5.34943e-09, -1.17279e-11, 2.60656e-14),
    6: (-11.0046, -8.6349e-07, -1.47483e-08, 1.29599e-10, -5.45254e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.142, 6.34, 1.79331),  # 1
    (70.027, 0.1, None),
    (50.803, 2.07, 1.64997),
    (15.872, 13.179, None),
    (0.0, 5.919, None),  # 5
    (115.786, 6.18, 1.81387),
    (-16.873, 9.346, 1.65222),
    (67.873, 3.927, None),
    (-104.08, 4.959, 1.71615),
    (-52.467, 72.725872, None),  # 10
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
