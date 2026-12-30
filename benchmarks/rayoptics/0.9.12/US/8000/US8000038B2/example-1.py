"""Miniature camera lens, 4 elements, 2.955 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.00608, -0.00468, 0.0908, -0.098, -0.525, -0.608, 5.71),
    4: (5.15, 0.0741, 0.147, 0.0791, 0.148, -1.24, -1.42),
    5: (-47.1, -0.0785, -0.0445, -0.0247, -3.66e-06, 0.012, 0.0139),
    8: (0.412, -0.0653, -0.0239, -0.00817, 0.00268, -0.00128, -0.000539),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.911, 0.29, 1.5071),  # 1
    (0.0, 0.39, 1.48749),
    (0.0, 0.11, 1.5737),
    (1.564, 0.684, None),
    (3.611, 0.115, 1.5071),  # 5
    (0.0, 0.304, 1.48749),
    (0.0, 0.355, 1.5071),
    (5.353, 0.928, None),  # 8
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
