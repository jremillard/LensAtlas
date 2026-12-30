"""Projection lens, 5 elements, 23.053 mm, f/3.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.9601e-06, 2.4697e-09, 4.3064e-13),
    2: (0.0, 1.6712e-06, -8.3494e-09, 3.4131e-11),
    3: (0.0, 9.251e-06, -6.4616e-08, -1.2929e-10),
    4: (0.0, 2.2946e-05, 5.6326e-08, 1.7998e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (92.3985, 2.0, 1.49084),  # 1
    (24.9425, 55.3159, None),
    (-27.3668, 5.0, 1.49084),
    (-24.8789, 6.0, None),
    (177.99, 17.0, 1.5168),  # 5
    (-28.5371, 10.0, None),
    (71.147, 1.5, 1.846672),
    (24.5363, 17.0, 1.5168),
    (-58.0667, 29.7001, None),  # 9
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
