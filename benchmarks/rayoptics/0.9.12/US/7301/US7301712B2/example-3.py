"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-59.1814, -0.1212, 0.31625, -0.97874, 0.98482),
    3: (-3.19, -0.098717, 0.0025463, -0.0026289, 0.0074538),
    4: (12.0804, -0.024281, -0.031148, 0.022428, 0.00062579),
    5: (-7.2129, -0.067698, 0.046894, -0.019662, 0.0017027),
    6: (0.0, -0.092594, 0.069802, -0.017483, -0.00057216),
    7: (-2.7819, -0.052887, 0.0006656, 0.0048128, -0.0005775),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-9.686, 1.6384, 1.52542),
    (-0.6937, 0.1018, None),
    (-5.1048, 0.6, 1.70514),
    (0.8648, 0.3762, None),  # 5
    (6.5333, 1.4299, 1.52542),
    (-1.4995, 1.0, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.7389, None),  # 9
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
