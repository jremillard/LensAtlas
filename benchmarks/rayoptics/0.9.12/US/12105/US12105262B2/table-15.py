"""Camera lens, 5 elements, 17.9628 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.776, -0.0006638, -1.364e-05, -1.37e-07, 1.889e-09, -2.214e-10),
    2: (0.183, -0.0008548, -2.273e-05, -2.557e-07, -1.674e-09, -3.297e-10),
    9: (41.137, -0.0004531, -3.009e-05, 3.328e-06, -2.299e-07, 5.24e-09),
    10: (-10.0, -0.0007443, 7.032e-07, -1.73e-07, 1.228e-09, 7.741e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.7958, 2.2704, 1.53),  # 1
    (5.9116, 1.7467, None),
    (0.0, 4.701, None),
    (38.4573, 4.3977, 1.62),
    (-13.2139, 0.0913, None),  # 5
    (9.2253, 3.6322, 1.59),
    (-33.7254, 3.5594, 1.74),
    (6.5423, 2.3009, None),
    (84.2092, 5.0193, 1.69),
    (-99.0279, 0.5847, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 2.3916, None),  # 12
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
