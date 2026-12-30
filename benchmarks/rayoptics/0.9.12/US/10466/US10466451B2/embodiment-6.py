"""Infrared projection lens, 2 elements, 3.3 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.2107, 0.19454, 0.60335, -3.1879, 11.561, -19.505, 14.016),
    4: (0.88834, 0.12563, 0.089542, -1.0412, 12.755, -41.414, 56.73),
    5: (0.11966, 0.47092, -59.872, 1086.2, -10821.0, 52250.0, -96260.0),
    6: (-0.60821, 0.4212, -3.8951, 18.267, -45.358, 56.576, -27.78),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.05, None),  # 1
    (0.0, 0.05, None),
    (0.86, 0.55, 1.6112),
    (1.79, 1.11, None),
    (-0.51, 1.03, 1.6112),  # 5
    (-0.63, 0.56, None),  # 6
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
