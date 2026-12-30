"""Miniature camera lens, 3 elements, 1.261 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.063  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (1.3254, -1.2526, 13.739, -494.71, 7510.9, -63337.0, 212720.0),
    4: (0.8127, -0.61063, -10.199, 109.09, 344.41, -6989.9, 19473.0),
    5: (-2.0708, -1.0513, -18.279, 727.82, -4606.1, 3298.2, 32064.0),
    6: (-3.8028, -3.1873, 26.712, -61.788, 765.11, -5629.6, 12124.0),
    7: (-0.36352, -4.9778, 19.927, -53.567, -96.477, 1019.2, -2013.0),
    8: (-0.51363, -2.2207, 4.7435, -9.6097, 11.568, -6.8359, -0.54213),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, -0.015, None),
    (1.064, 0.472, 1.544),
    (-0.717, 0.162, None),
    (-0.266, 0.203, 1.651),  # 5
    (-0.457, 0.03, None),
    (0.728, 0.356, 1.544),
    (0.849, 0.396, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.045, None),  # 10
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
