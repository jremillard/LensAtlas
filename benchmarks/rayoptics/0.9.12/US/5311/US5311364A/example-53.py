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
    3: (1.210521, 2.86512e-06, -1.04323e-08, -4.92375e-11, 7.13514e-13),
    10: (-0.059681, 2.63116e-06, -6.99761e-09, 6.26243e-11, -9.35823e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.501, 6.268, 1.72916),  # 1
    (99.258, 2.74, 1.78472),
    (44.62, 0.1, None),
    (16.216, 3.533, 1.84666),
    (10.832, 10.317, None),  # 5
    (-8.941, 2.89, 1.74077),
    (-12.478, 0.1, None),
    (-196.753, 1.0, 1.68893),
    (57.919, 6.122, 1.72916),
    (-20.707, 25.967, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.134718, None),  # 12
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
