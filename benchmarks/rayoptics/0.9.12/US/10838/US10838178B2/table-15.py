"""Wide-angle lens, 6 elements, 1.061 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.053  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.0049703, -0.00044717, 2.5517e-05, 3.8171e-07),
    4: (0.0, 0.024921, -0.046307, 0.034056, -0.01353),
    5: (0.0, -0.041003, -0.020725, 0.010995, -0.00029826),
    6: (0.0, -0.017391, 0.016124, -0.0078126, 0.0026098),
    8: (0.0, -0.01241, 0.015217, 0.0038469, -0.0088489),
    9: (0.0, -0.031065, 0.10001, -0.03706, 0.00035773),
    10: (0.0, -0.13903, 0.081622, -0.036918, 0.0017936),
    11: (0.0, -0.11076, 0.019145, -0.0061291, -0.00029473),
    12: (0.0, -0.083053, 0.025265, -0.0063226, 0.0004997),
    13: (0.0, 0.0057886, 0.0027944, 0.0043952, 0.00048272),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.18, 1.3, 1.589),  # 1
    (3.5, 1.771, None),
    (315.082, 0.582, 1.544),
    (1.444, 1.3, None),
    (-3.533, 1.345, 1.64),  # 5
    (-2.259, 0.384, None),
    (0.0, 0.584, None),
    (3.075, 1.254, 1.544),
    (-1.496, 0.066, None),
    (-2.416, 0.48, 1.64),  # 10
    (1.772, 0.053, None),
    (1.949, 1.616, 1.544),
    (-1.932, 1.036, None),
    (0.0, 0.9, 1.5168),
    (0.0, 0.3, None),  # 15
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
