"""Wide-angle lens, 5 elements, 2.84 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.006442, 0.0001142),
    2: (0.0, 0.01344, 0.0006217),
    3: (0.0, 0.03626, -0.003623),
    4: (0.0, 0.01823, -0.008231),
    5: (0.0, -0.007997, 0.0004921),
    6: (0.0, 0.006233, -0.0001225),
    8: (0.0, 0.01622, -0.003214),
    9: (0.0, 0.03151, -0.003623),
    10: (0.0, 0.06891, 0.004085),
    11: (0.0, 0.04243, 0.01005),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.498, 0.6, 1.535),  # 1
    (22.066, 0.606, None),
    (100.433, 0.6, 1.535),
    (1.948, 2.326, None),
    (-7.794, 1.205, 1.535),  # 5
    (-2.488, 1.051, None),
    (0.0, 0.381, None),
    (2.571, 1.308, 1.535),
    (-1.929, 0.1, None),
    (-1.596, 0.346, 1.614),  # 10
    (-6.276, 0.7, None),
    (0.0, 0.7, 1.517),
    (0.0, 1.552, None),  # 13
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
