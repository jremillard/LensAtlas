"""Wide-angle projection lens for a mirror chip, 11.257 mm, F/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-26.973907, 1.268671e-05, -1.40124e-08, 9.599903e-12, -3.473665e-15),
    2: (-0.043044, 6.080164e-05, 1.133503e-09, -3.810279e-11, 7.928239e-17),
    5: (-106.491112, 4.681539e-06, -1.235157e-07, 4.670941e-10, -7.569594e-13),
    6: (-0.719376, 4.522386e-06, -2.621143e-07, 1.49897e-09, -3.115547e-12),
    19: (8181.53906, -1.735505e-05, -3.594589e-08, 3.445454e-12, -7.17339e-14),
    20: (1.780692, -5.749135e-06, -3.207989e-08, 3.733309e-11, -9.642571e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (99.901, 5.0, 1.490901),  # 1
    (27.806, 5.99, None),
    (36.686, 2.0, 1.62041),
    (23.142, 14.769, None),
    (147.145, 4.2, 1.49091),  # 5
    (15.898, 17.55, None),
    (37.324, 4.504, 1.84666),
    (-338.388, 16.5, None),
    (0.0, 6.022, None),
    (148.21, 2.88, 1.48749),  # 10
    (-35.173, 2.733, None),
    (-20.098, 2.0, 1.80518),
    (23.125, 5.217, 1.48749),
    (-38.451, 1.55, None),
    (581.969, 4.085, 1.48749),  # 15
    (-44.686, 1.0, None),
    (115.239, 7.073, 1.58144),
    (-30.898, 1.0, None),
    (-1723.784, 5.117, 1.49091),
    (-38.589, 5.0, None),  # 20
    (0.0, 27.0, 1.5168),
    (0.0, 4.5, None),
    (0.0, 2.75, 1.472),
    (0.0, 1.55, None),  # 24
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
