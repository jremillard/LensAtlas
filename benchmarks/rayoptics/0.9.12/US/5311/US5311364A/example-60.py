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
    4: (-0.055108, -3.86205e-06, -1.64787e-08, 1.32954e-10, -2.29872e-12),
    7: (-0.012391, 5.70612e-06, -4.10811e-08, 9.18516e-10, -4.99304e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.403, 6.3, 1.816),  # 1
    (138.21, 1.728, 1.77622),
    (40.787, 0.1, None),
    (17.105, 3.184, 1.847),
    (11.224, 10.084, None),  # 5
    (-10.624, 2.411, 1.847),
    (-14.625, 0.1, None),
    (-91.884, 1.034, 1.79461),
    (82.505, 4.936, 1.835),
    (-20.791, 28.871, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.092539, None),  # 12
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
