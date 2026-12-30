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
    3: (0.046746, 1.51931e-07, 1.68787e-09, 6.75386e-11, 3.7855e-13),
    5: (0.015008, 3.96724e-06, 2.9425e-08, -3.50047e-10, -5.23492e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.079, 7.275, 1.816),  # 1
    (112.387, 2.474, 1.83356),
    (35.756, 0.426, None),
    (14.85, 2.413, 1.847),
    (10.566, 10.013, None),  # 5
    (-8.57, 1.901, 1.847),
    (-10.905, 0.398, None),
    (-88.369, 2.127, 1.82319),
    (111.874, 5.451, 1.81802),
    (-20.584, 27.205, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.03209, None),  # 12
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
