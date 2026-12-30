"""Projection lens with plastic aspheres, 53 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    3: (0.0, 1.3304, -0.65956, -1.9036, 1.5967, 2.2048, -1.7693, -4.0166, 3.7778, 0.17758),
    4: (0.0, 1.2935, -0.90188, -0.8989, 1.1773, 0.82699, -3.3632, 0.23424, 3.9352, -1.7857),
    7: (0.0, -0.22875, 0.31223, -1.2193, 0.39879, 1.0629, 5.4542, -29.84, 49.896, -33.882),
    8: (0.0, -0.082131, 0.039199, 0.57905, -3.8238, 4.6682, 2.6432, -7.0428, -1.3358, 2.7981),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.8936, 0.0747, 1.56883),  # 1
    (1.1095, 0.2262, None),
    (-3.9371, 0.1744, 1.491),
    (3.4053, 0.7406, None),
    (5.7561, 0.3817, 1.713),  # 5
    (-1.8391, 2.1653, None),
    (-2.8579, 0.2787, 1.491),
    (-1.1895, 0.01, None),
    (2.2877, 0.3362, 1.62041),
    (-1.1808, 0.0548, 1.64769),  # 10
    (1.1808, 0.4295, None),
    (2.0224, 0.3604, 1.58913),
    (-2.0224, 0.578, None),
    (0.0, 1.2208, 1.51633),
    (0.0, 0.0, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
