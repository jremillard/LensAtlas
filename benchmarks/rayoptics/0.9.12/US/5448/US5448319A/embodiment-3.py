"""Camera lens, 5 elements, 7 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00023491, -1.4307e-05, 1.0341e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (28.8168, 1.0, 1.51633),  # 1
    (4.1347, 2.8584, None),
    (0.0, 6.72, 1.8061),
    (0.0, 1.0, None),
    (0.0, 0.0, None),  # 5
    (15.9442, 2.4666, 1.6398),
    (-8.1751, 0.2, None),
    (8.0, 2.8402, 1.51633),
    (-7.0862, 2.5217, 1.80518),
    (5.4391, 1.7398, None),  # 10
    (22.0675, 2.5, 1.6968),
    (-7.1943, 3.2349, None),
    (0.0, 4.53, 1.54771),
    (0.0, 0.8, 1.5242),
    (0.0, 1.000132, None),  # 15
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
