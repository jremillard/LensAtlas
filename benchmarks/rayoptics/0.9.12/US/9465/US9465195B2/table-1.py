"""Camera lens, 6 elements, 29.011 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, -3.31420091e-05, 0.00063280078, -0.000794791014, 0.000516490736, -0.000185256318, 3.42570943e-05, -2.85113391e-06, 5.71858508e-08),
    6: (0.0, 2.52530968e-05, 0.000393468129, -0.000336277844, 0.000141716341, -2.6795542e-05, -5.25408104e-07, 8.03629915e-07, -7.33388738e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.2575, 0.8, 1.92286),  # 1
    (12.4999, 2.51, 1.882997),
    (132.363, 1.67, None),
    (0.0, 3.42, None),
    (-12.6926, 1.3, 1.568645),  # 5
    (42.2729, 1.24, None),
    (39.5446, 4.49, 1.729157),
    (-10.8939, 3.5, None),
    (-8.0453, 0.9, 1.688931),
    (-46.7537, 1.8, None),  # 10
    (53.3616, 4.2, 1.834807),
    (-51.1095, 1.67, None),
    (0.0, 2.8, 1.55),
    (0.0, 7.801306, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
