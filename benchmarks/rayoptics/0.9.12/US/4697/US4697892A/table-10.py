"""Projection lens for a television tube, 102.36 mm, F/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.326, 1.04e-07, -1.5e-11, 3.75e-15, -2.64e-19),
    3: (0.01, -1.15e-07, -3.12e-11, 4.57e-15, -3.11e-18),
    6: (0.01, 2.23e-07, 9.48e-11, -4.75e-14, 8.94e-18),
    8: (0.01, 2.76e-07, 2.18e-10, -1.19e-13, 0.0),
    9: (0.01, -3.49e-06, 3.29e-09, -1.41e-12, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (295.368, 9.104, 1.491),  # 1
    (774.508, 122.0, None),
    (66.132, 20.712, 1.491),
    (303.415, 5.397, None),
    (114.519, 12.406, 1.491),  # 5
    (-781.546, 29.954, None),
    (0.0, 5.0, 1.491),
    (-609.533, 29.426, None),
    (-47.954, 2.0, 1.491),
    (0.0, 1.782083, None),  # 10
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
