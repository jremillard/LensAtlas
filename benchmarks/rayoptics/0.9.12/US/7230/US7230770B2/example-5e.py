"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.35  # no value depends on it
DISTANCE = 614.209  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.348371e-06, 1.492361e-11, -3.574956e-15, -1.712115e-17, -1.443669e-20, 9.167589e-24),
    2: (-1.0, 1.702046e-06, 9.691752e-10, 8.188587e-12, -2.523602e-15, -4.950958e-18, 2.623718e-21),
    3: (-1.0, -3.434067e-06, 4.490748e-09, -3.256203e-13, -5.771461e-15, 3.728715e-18, -2.842311e-21),
    4: (-1.0, 3.543911e-06, -2.21963e-08, 7.69145e-11, -8.934695e-14, -4.171831e-17, 9.807816e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (211.0907, 6.5, 1.491738),  # 1
    (23.9799, 34.31563, None),
    (-71.6814, 5.5, 1.491738),
    (25.4075, 32.89334, None),
    (153.8035, 8.0, 1.833995),  # 5
    (-88.6562, 1.0, None),
    (0.0, 79.06017, None),
    (0.0, 8.9597, None),
    (-146.6234, 4.5, 1.48749),
    (-19.5596, 1.2, 1.833995),  # 10
    (-125.0379, 1.0, None),
    (-195.1786, 4.0, 1.62229),
    (-34.4484, 8.68541, None),
    (49.6446, 1.2, 1.833995),
    (29.6029, 7.5, 1.48749),  # 15
    (-60.8387, 0.2, None),
    (32.0703, 6.0, 1.48749),
    (-220.3389, 4.24, None),
    (0.0, 25.0, 1.60738),
    (0.0, 4.24, None),  # 20
    (0.0, 3.0, 1.52249),
    (0.0, 0.0, None),
    (0.0, 3.0, 1.5094),
    (0.0, 0.00059, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
