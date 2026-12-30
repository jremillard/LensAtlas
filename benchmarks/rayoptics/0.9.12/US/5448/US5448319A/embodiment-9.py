"""Camera lens, 3 elements, 7 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00057683, 1.3353e-05, 6.1032e-07),
    8: (0.0, -0.0007601, -0.00019291, -5.1452e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.6583, 1.1242, 1.48749),  # 1
    (3.341, 3.3199, None),
    (0.0, 6.8, 1.51633),
    (0.0, 1.0, None),
    (0.0, 0.6968, None),  # 5
    (6.1028, 2.6923, 1.80518),
    (2.2505, 2.4463, 1.60342),
    (-6.721, 5.5492, None),
    (0.0, 4.53, 1.54771),
    (0.0, 0.8, 1.5242),  # 10
    (0.0, 1.00013, None),  # 11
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
