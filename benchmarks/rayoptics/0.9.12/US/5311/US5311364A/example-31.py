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
    1: (-0.018862, -1.01049e-06, 1.91731e-09, -2.04957e-11, -8.56358e-14),
    5: (0.020362, 5.06392e-06, -3.294908e-08, 7.41789e-10, -6.613e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.149, 7.148, 1.816),  # 1
    (105.746, 3.149, 1.84666),
    (41.831, 0.1, None),
    (16.846, 2.744, 1.84666),
    (10.955, 10.002, None),  # 5
    (-8.682, 2.003, 1.84666),
    (-11.142, 0.1, None),
    (-103.393, 2.329, 1.84666),
    (133.142, 5.361, 1.816),
    (-20.671, 26.55, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.100069, None),  # 12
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
