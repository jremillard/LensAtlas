"""Wide-angle lens, 9 elements, 1.737 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.087  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    9: (-13.1674, -0.0010182, 0.0013932),
    10: (-2.8701, 0.004699, 0.00094454),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.533, 1.0, 1.816),  # 1
    (8.672, 2.836, None),
    (15.146, 0.9, 1.816),
    (6.344, 2.625, None),
    (26.438, 0.8, 1.8061),  # 5
    (6.169, 4.151, None),
    (30.091, 2.2, 1.92286),
    (-12.306, 3.516, None),
    (-5.943, 0.995, 1.58913),
    (-4.013, 0.1, None),  # 10
    (0.0, 0.677, None),
    (-4.275, 0.7, 1.80809),
    (8.879, 3.2, 1.59522),
    (-4.323, 0.2, None),
    (94.574, 2.0, 1.618),  # 15
    (-9.738, 0.1, None),
    (18.254, 2.0, 1.59522),
    (-16.277, 1.0, None),
    (0.0, 1.8, 1.51633),
    (0.0, 3.0, None),  # 20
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
