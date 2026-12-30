"""Camera lens, 10 elements, 100 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    3: (0.0, 0.004553, 9.829e-08, 5.007e-11, -1.916e-14, 5.896e-18),
    13: (0.0, -0.004326, -2.413e-08, 6.084e-11, -2.496e-14, 4.423e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (209.22, 12.31, 1.816),  # 1
    (-4382.55, 0.29, None),
    (0.0, 5.77, 1.51742),
    (71.72, 16.73, 1.816),
    (298.96, 2.28, None),  # 5
    (2797.06, 5.1, 1.51742),
    (51.87, 17.88, None),
    (0.0, 17.88, None),
    (-51.11, 3.47, 1.80518),
    (125.0, 25.96, 1.816),  # 10
    (-71.44, 3.94, None),
    (-59.32, 4.81, 1.80518),
    (0.0, 0.29, None),
    (-428.25, 14.42, 1.883),
    (-93.85, 0.19, None),  # 15
    (986.86, 10.77, 1.883),
    (-190.57, 0.96, None),
    (142.39, 8.94, 1.55963),
    (961.53, 75.07048, None),  # 19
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
                coefs=[*terms],  # starts with r^2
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
