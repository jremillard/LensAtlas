"""Projection television lens, 105.529 mm F/1.15, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5766.55, 1.64296e-07, 5.597e-11, -4.68452e-15, 2.94115e-19),
    2: (336.183, 2.60315e-07, 6.54447e-11, -6.51488e-15, 1.26936e-18),
    3: (-0.00286337, -3.94908e-08, 4.33918e-11, -1.30657e-14, 3.55685e-18),
    4: (-682.145, 4.70502e-07, 3.56131e-11, 4.9373e-15, 1.75131e-18),
    7: (-2.96204, -2.48603e-06, 4.33827e-10, -1.78309e-13, -3.32527e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4801.307, 6.9, 1.49383),  # 1
    (1312.813, 120.0, None),
    (84.412, 22.05, 1.49383),
    (1816.883, 12.68, None),
    (1902.01, 15.4, 1.59143),  # 5
    (-131.907, 88.24, None),
    (-66.876, 6.0, 1.49383),
    (0.0, 3.9, 1.41),
    (0.0, 11.1, 1.50701),  # 9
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
