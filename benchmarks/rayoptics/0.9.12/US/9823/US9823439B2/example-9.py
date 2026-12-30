"""Miniature camera lens, 5 elements, 4.03 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.221, 0.04285, 0.03676, -0.08529, 0.08817, -0.04213, -0.02306, 0.0),
    3: (0.0, -0.2288, 0.07823, 0.6788, -1.461, 1.188, -0.3894, 0.01377),
    4: (0.0, -0.2664, 0.3906, 0.3689, -1.301, 1.169, -0.2729, -0.07337),
    5: (-11.14, -0.04846, 0.4099, -0.8519, 2.844, -5.992, 6.434, -2.616),
    6: (0.0, -0.2365, 0.1547, -1.07, 3.659, -6.371, 5.532, -1.79),
    7: (0.0, -0.1999, 0.083, -0.507, 1.354, -1.789, 1.201, -0.3049),
    8: (99.0, 0.1309, -0.1855, 0.07032, 0.006241, -0.02256, 0.008945, -0.001048),
    9: (-7.086, 0.3258, -0.3346, 0.1834, -0.06511, 0.01433, -0.001731, 8.623e-05),
    10: (0.0, -0.07647, -0.04924, 0.04319, -0.01258, 0.001806, -0.0001275, 3.445e-06),
    11: (-6.504, -0.08871, 0.03026, -0.009753, 0.002056, -0.0002336, 1.156e-05, -1.005e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.309, None),  # 1
    (1.454, 0.599, 1.5438),
    (6.011, 0.052, None),
    (11.135, 0.235, 1.6503),
    (3.984, 0.413, None),  # 5
    (-28.836, 0.31, 1.5348),
    (-18.091, 0.557, None),
    (45.466, 0.659, 1.5438),
    (-2.257, 0.081, None),
    (6.204, 0.58, 1.5348),  # 10
    (1.184, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.465, None),  # 13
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
