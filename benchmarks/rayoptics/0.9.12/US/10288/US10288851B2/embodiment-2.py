"""Infrared lens, 4 elements, 1.632 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.082  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.59616, 0.0061021, 0.077156, -6.233, 55.739, -186.29, 227.38),
    4: (26.402, 0.10125, -0.18684, -0.10194, 1.5587, 7.8677, 0.0),
    5: (1.4962, -0.62204, -6.8131, 49.522, -147.1, 167.36, 48.794),
    6: (-0.54963, -0.86241, 5.2831, -29.583, 124.96, -229.01, 157.13),
    7: (-0.52974, -1.6827, 3.8521, 17.025, -61.405, 72.037, -25.062),
    8: (0.057737, -1.4091, 3.9033, -7.5597, 13.112, -15.109, 7.7291),
    9: (-86.143, -0.0069176, -0.92451, 1.4265, -0.89919, 0.27222, -0.033135),
    10: (-21.293, 0.5372, -1.5079, 1.5043, -0.79129, 0.22164, -0.026095),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.011, None),  # 1
    (0.0, -0.011, None),
    (0.945, 0.378, 1.5275),
    (2.936, 0.341, None),
    (-1.505, 0.474, 1.6157),  # 5
    (-0.577, 0.149, None),
    (-0.564, 0.456, 1.5275),
    (-0.973, 0.03, None),
    (1.634, 0.352, 1.5275),
    (1.436, 0.49, None),  # 10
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
