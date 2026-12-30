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
    3: (0.429091, 9.59661e-07, 1.46103e-08, 2.54603e-10, -7.61938e-13),
    4: (-0.052498, -4.48434e-06, 2.4733e-08, 1.81893e-10, 5.49511e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.447, 6.706, 1.72916),  # 1
    (88.776, 3.119, 1.78472),
    (44.44, 0.1, None),
    (16.766, 3.346, 1.84666),
    (10.932, 9.754, None),  # 5
    (-8.587, 2.57, 1.74077),
    (-11.378, 0.1, None),
    (-139.506, 1.0, 1.68893),
    (61.711, 5.498, 1.72916),
    (-20.729, 26.349, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.128593, None),  # 12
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
