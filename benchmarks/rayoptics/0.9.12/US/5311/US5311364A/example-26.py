"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.020553, -1.11466e-06, 3.22682e-09, -1.15008e-11, -3.70485e-13),
    3: (0.452788, 1.16338e-06, -1.80592e-08, -2.71303e-10, 3.66208e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.82, 6.604, 1.72916),  # 1
    (110.237, 3.482, 1.78472),
    (44.391, 0.1, None),
    (15.208, 3.102, 1.84666),
    (10.405, 9.75, None),  # 5
    (-8.494, 2.539, 1.74077),
    (-11.316, 0.1, None),
    (-121.248, 1.0, 1.68893),
    (64.404, 5.547, 1.72916),
    (-20.306, 26.487, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.02814, None),  # 12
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
