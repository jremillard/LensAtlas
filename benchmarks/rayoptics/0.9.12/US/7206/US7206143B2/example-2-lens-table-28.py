"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (4.6395, -0.030854, 0.053138, -0.026513, 0.0090609),
    5: (-62.6728, 0.018267, -0.017899, 0.0031652, 0.0),
    6: (771.1171, 0.057657, -0.030982, 0.0066834, 0.0),
    7: (-1.0467, 0.022897, -0.0047964, 0.0029245, 0.00016877),
    8: (-2.821, -0.021878, -0.0029258, 0.0011735, -7.1091e-05),
    9: (-2.5376, -0.036646, 0.00501, -0.00065295, 5.2524e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (3.0843, 0.8564, 1.60311),
    (-10.6426, 0.3922, None),
    (-3.3263, 0.6, 1.57268),
    (4.6349, 0.2, None),  # 5
    (-46.2321, 1.0375, 1.50913),
    (-2.2089, 0.2, None),
    (1.7661, 0.8, 1.50913),
    (1.5032, 1.5351, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.5287, None),  # 11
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
