"""Optical disc lens or collimator, 2 elements, 3.734 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it
DISTANCE = 21.342  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.5249, -1.6911e-05, 0.0, 0.0, 0.0),
    2: (-0.90204, 1.6006e-05, -8.6971e-08, -1.7393e-10, 0.0),
    3: (-0.50617, 0.00087233, 8.861e-05, 7.5084e-06, -1.2282e-06),
    4: (-22.551, 0.013184, -0.003629, 0.00062866, -4.9979e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.844, 2.0, 1.4981),  # 1
    (-11.754, 3.0, None),
    (2.13, 2.6, 1.4981),
    (-8.053, 1.57, None),
    (0.0, 0.6, 1.58),  # 5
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
