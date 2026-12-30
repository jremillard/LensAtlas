"""Endoscope objective, 7 elements, 0.547 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.028  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.172083, -0.21606, 0.0971054, 0.0),
    6: (-5.101829, 0.0770935, -0.0124607, -0.00617295, 0.00185243),
    18: (0.0, 0.159629, -0.124019, 0.142429, -0.0489314),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.294118, 1.883),  # 1
    (0.8479, 0.487395, None),
    (0.0, 0.464607, 1.9343),
    (-3.36303, 0.084034, None),
    (-8.40336, 0.840336, 1.5163),  # 5
    (1.22079, 0.533938, None),
    (0.0, 0.504202, 1.5163),
    (0.0, 0.02521, None),
    (0.0, 0.281827, None),
    (5.09426, 0.94958, 1.792),  # 10
    (-5.09426, 0.130195, None),
    (2.79328, 1.310924, 1.7292),
    (-2.79328, 0.327731, 1.9343),
    (0.0, 0.084034, None),
    (0.0, 0.336134, 1.5163),  # 15
    (0.0, 0.084034, None),
    (2.89916, 1.159664, 1.5163),
    (-2.43697, 0.554439, None),
    (0.0, 0.756303, 1.5163),
    (0.0, 0.588235, 1.5163),  # 20
    (0.0, 0.0, None),  # 21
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
