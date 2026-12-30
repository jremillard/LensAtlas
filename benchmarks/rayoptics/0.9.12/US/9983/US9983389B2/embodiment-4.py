"""Camera lens, 7 elements, 1.92 mm, f/2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.001062954, 9.513122e-05, -4.2725e-06, 7.038841e-08),
    4: (-1.0, 0.001748946, 8.412154e-06, 4.163666e-05, -2.452467e-06),
    13: (0.0, -0.003229336, 0.0001713128, -1.75586e-05, 6.737792e-08),
    14: (0.0, 0.001163219, 7.964022e-06, 8.021292e-07, -7.233551e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.852, 0.8, 1.835),  # 1
    (6.0, 1.9, None),
    (8.842, 0.8, 1.74),
    (3.0, 3.88, None),
    (-4.3, 2.5, 1.618),  # 5
    (-8.419, 0.1, None),
    (9.299, 1.3, 1.847),
    (-37.126, 0.5, None),
    (0.0, 2.3, None),
    (5.158, 2.0, 1.593),  # 10
    (-4.179, 0.5, 1.847),
    (8.616, 0.36, None),
    (6.401, 2.27, 1.69),
    (-5.495, 3.15, None),
    (0.0, 0.3, 1.517),  # 15
    (0.0, 0.3, None),
    (0.0, 0.5, 1.517),
    (0.0, 0.54, None),  # 18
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
