"""Wide-angle lens, 7 elements, 2.24 mm, f/2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.01028, -0.00475, 0.000166, -9.8e-05, 1.12e-05),
    6: (-0.18758, -0.00073, 0.000548, -0.00011, 2.4e-05),
    13: (-0.788, -0.00539, 0.000305, -1.3e-05, 2.65e-07),
    14: (-5.95155, -0.00404, 0.00019, -9.1e-06, 6.75e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.0, 0.7, 1.7725),  # 1
    (3.3, 2.1356, None),
    (28.8197, 0.5, 1.5891),
    (2.3418, 1.5235, None),
    (-16.5, 1.8, 1.5311),  # 5
    (-9.5605, 0.1, None),
    (8.4557, 2.2, 1.5174),
    (-3.8111, 0.0, None),
    (0.0, 1.8487, None),
    (5.0173, 2.6, 1.5891),  # 10
    (-3.0, 0.48, 1.8051),
    (5.3655, 0.2453, None),
    (4.371, 3.0212, 1.5311),
    (-5.3017, 1.2788, None),
    (0.0, 0.8, 1.5167),  # 15
    (0.0, 0.7625, None),  # 16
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
