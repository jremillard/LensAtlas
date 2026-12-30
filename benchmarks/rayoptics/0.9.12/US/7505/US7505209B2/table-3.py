"""Projection lens, 8 elements, 5.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (10.07125, 1.42203e-05, -1.1215e-08, 8.27069e-12, -3.05092e-15),
    2: (-3.37495, 1.25851e-05, 9.03585e-09, -3.32153e-11, 1.65379e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (205.0, 4.0, 1.52),  # 1
    (41.5317, 9.8028, None),
    (58.3836, 3.5, 1.62),
    (18.2744, 10.4571, None),
    (357.475, 2.4, 1.49),  # 5
    (18.9214, 61.3242, None),
    (38.2723, 5.1, 1.81),
    (-525.5819, 23.7571, None),
    (24.5743, 4.0, 1.49),
    (-39.3351, 0.9763, None),  # 10
    (-22.2536, 2.0, 1.85),
    (15.2251, 6.5, 1.5),
    (-25.7044, 3.8957, None),
    (30.9257, 6.0, 1.67),
    (-30.8029, 3.0437, None),  # 15
    (0.0, 10.0, 1.52),
    (0.0, 4.5, None),
    (0.0, 3.0, 1.49),
    (0.0, 0.48, None),  # 19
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
