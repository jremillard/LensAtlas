"""Projection lens, 7 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (0.0, -0.045553, 0.32388, -0.36621, 0.21686, -0.033163, -0.05856, -0.042026, 0.03046, 0.13276, 0.16897, 0.034396, -0.37377),
    4: (0.0, -0.056558, 0.2384, -0.2898, -0.1389, 0.16183, -0.038183, -0.10659, -0.041166, 0.096265, 0.28088, 0.25612, -1.083),
    14: (0.0, 0.0, -0.039005, -0.0539, 0.0014388, -0.043694, -0.041959, 0.012586, -0.01658, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, -0.016441, -0.0037355, -0.10696, 0.029177, -0.028975, 0.0025934, -0.002122, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.075, 0.09, 1.5163),  # 1
    (0.94, 0.34, None),
    (2.915, 0.13, 1.491),
    (1.049, 1.13, None),
    (0.0, 0.21, None),  # 5
    (1.744, 0.29, 1.7234),
    (-8.405, 1.21, None),
    (-1.01, 0.06, 1.8052),
    (3.053, 0.02, None),
    (4.843, 0.43, 1.6031),  # 10
    (-1.212, 0.19, None),
    (2.456, 0.55, 1.4875),
    (-1.924, 0.01, None),
    (1.801, 0.27, 1.491),
    (4.989, 0.55, None),  # 15
    (0.0, 1.54, 1.5163),
    (0.0, -0.008502425, None),  # 17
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
