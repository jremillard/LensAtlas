"""Dot projector lens, 3 lenses, 3.57 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-20.8263, 0.78499, -1.0106, 2.7814, -5.0633, 7.5914, -41.043, 65.116),
    2: (-6.6628, 0.97041, -0.04713, 5.4882, -46.017, 293.1, -1128.2, 1496.4),
    3: (-99.0, -0.14075, -0.0576, -5.0503, 41.943, -192.23, 464.47, -483.65),
    4: (50.0, 0.44525, -1.3057, 2.4192, -2.5876, 0.79885, 0.60701, -0.33933),
    5: (-20.3684, -0.00749, 0.001079, 0.046866, -0.01817, -0.01764, 0.011582, -0.00201),
    6: (-0.0456, 0.018257, -0.00055, 0.003564, 0.003035, -0.00135, 0.000727, 0.000403),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4043, 0.6748, 1.53),  # 1
    (0.8395, 0.4667, None),
    (134.3729, 0.4221, 1.53),
    (-18.3366, 0.3987, None),
    (-2.4465, 0.9877, 1.81),  # 5
    (-1.3813, 0.05, None),
    (0.0, 500.0, None),  # 7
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
