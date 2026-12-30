"""Small lens for an image sensor, 2 elements, 5.99 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it
DISTANCE = 307.332  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.87101, 0.00625802, -3.80279e-05, 0.0, 0.0),
    2: (-1.31636, -0.0258346, 0.00474393, 0.0, 0.0),
    3: (-1.49829, -0.0559767, 0.0106388, -0.00144178, 7.92364e-05),
    4: (-7.37499, 0.00481425, -0.00500481, 0.000940866, -6.45239e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.124, 6.0, 1.49399),  # 1
    (12.581, 0.5, None),
    (2.366, 1.0, 1.49399),
    (2.031, 1.0525, None),  # 4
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
