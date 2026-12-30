"""Illumination lens of a lithography machine with an aspheric plate, 191.661 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 2.67464e-07, -4.37472e-11, 1.28068e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 69.1, None),  # 1
    (82.114, 8.5, 1.508456),
    (70.0, 20.0, None),
    (106.227, 22.0, 1.508456),
    (583.427, 1.0, None),  # 5
    (123.864, 9.0, 1.508456),
    (114.431, 140.2, None),
    (133.538, 39.5, 1.508456),
    (-214.674, 1.9, None),
    (364.832, 8.5, 1.508456),  # 10
    (193.139, 27.4, None),
    (0.0, 8.0, 1.508456),
    (0.0, 28.9, None),  # 13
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
