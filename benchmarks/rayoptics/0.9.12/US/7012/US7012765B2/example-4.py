"""Camera lens, 4 elements, 4.65 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-100.0, 0.0265868, -0.0486628, 0.0, 0.0, 0.0),
    2: (0.515673, -0.017109, 0.00155738, -0.00314882, 0.0, 0.0),
    3: (-0.723406, -0.000654775, 0.00792681, 0.00290611, 0.0, 0.0),
    4: (59.569, -0.00251279, -0.000165511, 0.0, 0.0, 0.0),
    5: (50.5657, 0.0010208, 0.000278159, 0.000273319, 0.0, 0.0),
    6: (-3.26915, -0.0441255, 0.0177371, -0.00384091, 0.000722174, -5.28995e-05),
    7: (-0.574369, -0.0408524, 0.00631477, -0.000878856, 4.15237e-05, -1.79587e-06),
    8: (-5.42493, -0.0260921, 0.00425295, -0.000552348, 2.50787e-05, -1.85705e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.825, 1.32, 1.525),  # 1
    (-1.993, 0.55, None),
    (-1.22, 0.68, 1.583),
    (-16.083, 0.15, None),
    (-20.553, 1.4, 1.525),  # 5
    (-1.538, 0.15, None),
    (3.124, 0.75, 1.583),
    (1.897, 1.05, None),
    (0.0, 0.47, 1.5488),
    (0.0, 0.2, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.7598939, None),  # 12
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
