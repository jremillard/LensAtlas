"""Camera lens, 12 elements, 21.7 mm, f/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.83717, 1.75853e-06, -6.9705e-10, 4.47705e-13),
    20: (0.105027, -2.30976e-06, 1.58987e-09, -1.42683e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (62.306, 3.2, 1.49171),  # 1
    (27.36, 14.31, None),
    (61.122, 2.5, 1.60311),
    (26.642, 15.49, None),
    (156.115, 4.98, 1.834),  # 5
    (-191.609, 3.51, None),
    (38.331, 2.0, 1.6968),
    (24.097, 5.55, None),
    (30.991, 3.27, 1.84666),
    (40.477, 12.82, None),  # 10
    (-81.437, 4.56, 1.834),
    (-35.241, 16.01, None),
    (-41.023, 2.5, 1.84666),
    (43.793, 18.5, 1.6968),
    (-43.88, 0.2, None),  # 15
    (49.901, 14.05, 1.60311),
    (1849.845, 0.2, None),
    (112.604, 7.01, 1.60311),
    (10273.679, 12.76, None),
    (48.228, 10.99, 1.49171),  # 20
    (-129.938, 4.61, None),
    (-44.538, 3.0, 1.51633),
    (6774.193, 9.914682, None),  # 23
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
