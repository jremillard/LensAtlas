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
    3: (0.60636, 1.567e-06, -8.87205e-09, -7.15108e-11, 1.0318e-12),
    8: (9.710604, -1.3376e-06, 6.51084e-09, -5.34907e-12, 1.9158e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.552, 6.508, 1.72916),  # 1
    (97.28, 2.718, 1.78472),
    (40.372, 0.1, None),
    (14.149, 2.905, 1.84666),
    (10.096, 10.033, None),  # 5
    (-8.902, 2.661, 1.74077),
    (-12.03, 0.1, None),
    (-120.239, 1.0, 1.68893),
    (68.426, 5.667, 1.72916),
    (-20.378, 28.265, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.005135015, None),  # 12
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
