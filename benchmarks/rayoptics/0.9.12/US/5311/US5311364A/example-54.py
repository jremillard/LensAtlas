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
    3: (0.063843, 2.43121e-07, -2.31338e-09, -1.33121e-11, 2.43194e-13),
    10: (-0.008317, 3.77233e-07, -9.4607e-10, -2.05265e-12, -3.37376e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.082, 7.041, 1.816),  # 1
    (114.666, 2.157, 1.84312),
    (34.722, 0.396, None),
    (13.444, 2.326, 1.847),
    (9.973, 10.264, None),  # 5
    (-8.678, 1.883, 1.84433),
    (-11.083, 0.387, None),
    (-87.129, 2.206, 1.83899),
    (131.837, 5.55, 1.81808),
    (-20.55, 27.341, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.168087, None),  # 12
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
