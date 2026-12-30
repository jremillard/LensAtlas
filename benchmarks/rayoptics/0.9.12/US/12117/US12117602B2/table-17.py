"""Camera lens, 11 elements, 0.71645 mm, f/3.6623. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.036  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-4.6518, 0.35553, -0.37848, 0.41948, -0.31048, 0.106),
    5: (0.0, -0.11803, -0.038081, 0.0, 0.0, 0.0),
    6: (0.0, -0.10644, -0.041513, 0.0, 0.0, 0.0),
    19: (0.0, -0.025373, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 0.020486, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.25, 1.883),  # 1
    (1.049, 0.9609, None),
    (0.0, 0.25, 1.834),
    (2.9201, 0.39, None),
    (1.8022, 0.4386, 1.497),  # 5
    (2.4247, 1.03852, None),
    (0.0, 1.0, 1.494),
    (0.0, 0.2338, None),
    (0.0, 0.1, None),
    (1.8323, 0.6035, 1.76182),  # 10
    (-1.3953, 0.3644, 1.816),
    (1.8982, 0.273, None),
    (2.5712, 0.7054, 1.497),
    (-1.361, 0.25, 1.80518),
    (-3.7471, 0.1, None),  # 15
    (3.6004, 0.6856, 1.43875),
    (-2.5684, 0.25, 1.80518),
    (0.0, 0.1, None),
    (3.5622, 0.8149, 1.43875),
    (-2.03, 0.65, None),  # 20
    (0.0, 0.2, 1.51633),
    (0.0, 0.18, None),
    (0.0, 4.3, 1.63854),
    (0.0, 0.35, 1.51633),
    (0.0, 0.0518, None),  # 25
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
