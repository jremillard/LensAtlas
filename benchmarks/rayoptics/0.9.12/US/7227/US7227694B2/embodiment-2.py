"""Camera lens, 7 elements, 24.038 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    8: (-1.0823796, -9.3001766e-06, -0.00013006444, 2.0496026e-05, -7.7840725e-07, 1.0761839e-06, -2.7179305e-08, -2.8556182e-08, -2.8768881e-10),
    9: (-1.1753559, -6.1817895e-05, 0.0002472028, 2.4490749e-05, 9.6305039e-07, 1.5394581e-06, 9.5417823e-09, -2.0860561e-08, -3.9700251e-10),
    12: (-1.7396049, -0.00023001951, 8.924563e-05, -1.5441178e-05, -9.1490877e-07, -9.7602312e-08, 2.5252042e-08, 2.3585694e-09, -4.4441539e-10),
    13: (0.3145055, 0.00025040253, 0.00036725526, 2.5978329e-05, -3.5964841e-06, -5.2302006e-07, 4.3743313e-08, 7.3712288e-09, -8.1498257e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-28.9663, 0.7, 1.64769),  # 1
    (17.067, 0.1, None),
    (12.9706, 2.357, 1.83481),
    (44.3656, 0.24, None),
    (12.9705, 2.592, 1.755),  # 5
    (285.6641, 1.348, None),
    (0.0, 0.952, None),
    (-48.8547, 1.0, 1.80518),
    (786.6191, 0.687, None),
    (-66.8617, 5.157, 1.72916),  # 10
    (-8.8918, 0.325, None),
    (-6.4481, 1.835, 1.49023),
    (-9.1797, 4.708, None),
    (-8.5018, 1.0, 1.53172),
    (-43.7486, 9.49916, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
