"""Camera lens, 6 elements, 3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.0011316, -0.00026074, 1.8543e-05),
    2: (0.0, -0.0039941, -0.00052445, 1.4191e-05),
    6: (0.0, -0.016175, -0.00085626, 0.0011676),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.7557, 0.8, 1.5254),  # 1
    (3.2988, 6.0, None),
    (3.1074, 1.0, 1.58144),
    (7.0244, 2.0, None),
    (0.0, 1.5189, None),  # 5
    (-66.1397, 0.7, 1.68893),
    (1.8, 1.5, 1.6935),
    (-2.7565, 0.5, None),
    (0.0, 0.8, 1.51633),
    (0.0, 0.5, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.188818, None),  # 12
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
