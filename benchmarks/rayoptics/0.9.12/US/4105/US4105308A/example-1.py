"""Plastic telephoto lens for an instant camera, 3 elements, 114.3 mm, f/9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 5.93627e-06, -8.38722e-10, -2.08289e-11, 2.4179e-14),
    4: (-1.0, 8.53173e-06, 2.16075e-07, -9.51837e-10, -2.63674e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.86338, 6.5532, 1.49),  # 1
    (3184.2964, 1.7018, None),
    (-145.39412, 5.0292, 1.59),
    (16.91759, 5.2324, None),
    (45.03075, 1.2954, 1.59),  # 5
    (-112.97869, 1.27, None),
    (0.0, 92.05654, None),  # 7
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
out["back_focus"] = None  # this program cannot calculate it
print(json.dumps(out))
