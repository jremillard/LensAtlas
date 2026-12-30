"""Wide-angle lens, 7 elements, 2.26 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (94.32793, -0.00277, 0.000518, -0.00021, 3.6e-05),
    6: (6.676489, 0.000536, 0.000343, -6.72e-05, 1.84e-05),
    13: (-1.34768, -0.00615, 0.000573, -9.07e-05, 6e-06),
    14: (-14.2459, -0.00876, 0.000907, -8.55e-05, 2.68e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.0, 0.7, 1.7725),  # 1
    (3.3, 2.0693, None),
    (22.5039, 0.5, 1.5891),
    (2.234, 1.4852, None),
    (-27.6196, 1.8, 1.5311),  # 5
    (-14.093, 0.1, None),
    (7.3398, 2.2, 1.5174),
    (-3.815, 0.0, None),
    (0.0, 1.7642, None),
    (5.0089, 2.6, 1.5891),  # 10
    (-3.0, 0.48, 1.8051),
    (5.7104, 0.1474, None),
    (4.4845, 2.739, 1.5311),
    (-5.8624, 1.4043, None),
    (0.0, 0.8, 1.5167),  # 15
    (0.0, 0.8728, None),  # 16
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
