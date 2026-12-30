"""Optical pickup lens, 1 element, 2.928 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 1
EPD = 0.15  # no value depends on it
DISTANCE = 15.145  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.08016, -0.00640957, -0.00223361, 0.000410737, -0.000350889),
    2: (-0.908246, 0.0116397, -0.00498123, 5.01327e-05, 4.83135e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.54, 2.43, 1.51922),  # 1
    (-2.54979, 1.848, None),
    (0.0, 1.2, 1.55),
    (0.0, 0.0, None),  # 4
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
out["mag"] = magnification(lens)
out["image"] = None  # this program cannot calculate it
print(json.dumps(out))
