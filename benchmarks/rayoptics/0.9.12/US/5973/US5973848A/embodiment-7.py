"""Projection lens, 9 elements, 19.97 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (30.0, 8.18671e-06, -5.6906e-09, 3.7635e-12, -8.00916e-16),
    2: (30.0, 7.1991e-06, -6.65014e-09, 5.40966e-12, -1.91931e-15),
    17: (-29.61878, 9.30485e-06, -2.04868e-08, -2.10749e-11, 2.97159e-14),
    18: (30.0, 1.08415e-05, -1.51952e-08, -2.10847e-11, 3.1066e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10133.99691, 6.44, 1.49091),  # 1
    (918.67295, 0.3, None),
    (91.29158, 2.5, 1.6968),
    (30.55128, 8.03, None),
    (82.06807, 2.5, 1.61293),  # 5
    (57.09781, 0.8, None),
    (63.1729, 2.5, 1.63854),
    (34.25805, 48.5, None),
    (55.99976, 4.5, 1.69894),
    (-159.05328, 4.96, None),  # 10
    (0.0, 25.7, None),
    (-38.41747, 4.5, 1.78472),
    (34.29676, 12.54, 1.6968),
    (-82.22438, 0.3, None),
    (51.10917, 16.0, 1.63854),  # 15
    (-64.18314, 0.3, None),
    (86.97034, 2.8, 1.49091),
    (458.41195, 11.0, None),
    (0.0, 38.0, 1.5168),
    (0.0, 7.641306, None),  # 20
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
