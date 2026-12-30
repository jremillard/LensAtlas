"""Camera lens, 3 elements, 3.75 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, 0.10215, -0.12757, 0.13558, -0.043424),
    5: (-1.598452, -0.011105, -0.005636, 0.017281, -0.001576),
    6: (-1.462717, -0.044799, 0.003302, 0.000607, -0.000176),
    7: (-1.139131, -0.040271, 1.4818e-05, 0.000568, -7.0572e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (1.934, 1.0, 1.48749),
    (-38.0, 0.49, None),
    (-1.038, 0.94, 1.50914),
    (-1.465, 0.1, None),  # 5
    (1.92, 1.16, 1.50914),
    (2.108, 0.5, None),
    (0.0, 0.45, 1.51633),
    (0.0, 0.2, None),
    (0.0, 0.3, 1.51633),  # 10
    (0.0, 0.4977795, None),  # 11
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
