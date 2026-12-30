"""Camera lens, 4 elements, 12.43 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.4715, -0.00069929, -0.00026008, 5.8927e-06, -6.5022e-06, 0.0, 0.0),
    3: (-96.9039, -0.0012074, -0.0011305, 0.00013988, -7.8622e-06, 0.0, 0.0),
    4: (-28.8472, 0.0027431, -0.00045763, 9.6079e-05, -3.8713e-06, 0.0, 0.0),
    5: (45.3025, -0.02893, 0.026648, -0.0070799, 0.00066678, 0.0, 0.0),
    6: (-7.2186, -0.055932, 0.038146, -0.010291, 0.00098777, 0.0, 0.0),
    7: (18.8341, -0.033314, 0.010221, -0.0027824, 0.00027229, 0.0, 0.0),
    8: (96.3169, -0.049298, 0.0035203, -0.00017875, -0.00021692, 6.608e-06, 9.2997e-06),
    9: (6.1947, -0.038349, 0.0030474, 0.00062855, -0.00056109, 0.00013101, -1.2095e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.653, None),  # 1
    (4.0663, 2.1197, 1.546),
    (-31.8743, 0.0483, None),
    (-12.245, 2.5456, 1.656),
    (35.8546, 0.0678, None),  # 5
    (8.7858, 1.01, 1.546),
    (9.9413, 1.2179, None),
    (22.0526, 1.0523, 1.546),
    (5.9053, 0.6274, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 3.631, None),  # 11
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
