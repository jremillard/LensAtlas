"""Wide angle projection television lens, 59.1 mm F/1.16, table VI. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.981e-08, 1.89e-11, 1.219e-14, 2.274e-18, 2.37e-22, 1.182e-25),
    2: (-5.0, 2.238e-07, 1.252e-11, 2.159e-15, 1.998e-18, 5.325e-22, -2.579e-25),
    3: (0.0, -6.941e-07, -9.361e-11, 4.423e-14, 2.426e-17, 6.12e-22, -4.893e-24),
    4: (0.01, 3.545e-07, 2.113e-10, 3.29e-15, -1.981e-16, 1.905e-19, 3.42e-22),
    5: (-1.0, 6.922e-07, -4.598e-11, 9.031e-14, -8.441e-17, -3.861e-21, -3.893e-24),
    6: (0.01, 6.657e-07, 4.229e-10, -4.867e-14, -1.235e-16, 1.87e-21, 9.654e-24),
    7: (0.01, -8.942e-07, -3.251e-10, 8.248e-14, 6.633e-17, 1.286e-20, -2.432e-24),
    8: (0.0, 1.801e-07, 3.124e-10, 1.344e-14, 1.83e-18, 1.112e-21, -1.887e-24),
    9: (-1.0, -9.686e-06, 2.1e-09, -1.94e-11, 1.882e-14, 1.225e-17, -2.295e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (642.408, 12.755, 1.491),  # 1
    (-139.861, 0.1, None),
    (1192.621, 6.243, 1.491),
    (52.068, 38.772, None),
    (47.349, 24.54, 1.491),  # 5
    (-244.468, 0.239, None),
    (137.31, 19.205, 1.491),
    (-66.802, 34.69, None),
    (-33.87, 2.0, 1.491),
    (0.0, 9.541926, None),  # 10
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
