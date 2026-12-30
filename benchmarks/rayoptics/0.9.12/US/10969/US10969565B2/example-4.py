"""Dot projector lens, 4 lenses, 4.49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0414, 0.5919, -0.95682, 1.5246, 1.4408, -1.8549, 0.0, 0.0),
    2: (0.0, 0.67315, 5.7754, -61.253, 410.49, -1285.2, 1810.7, -945.51),
    3: (0.0, -0.06143, -14.837, 560.8, -12459.0, 146140.0, -899120.0, 2247000.0),
    4: (-27.1896, 1.7728, -7.6106, 90.3, -1097.0, 8771.2, -38775.0, 71022.0),
    5: (-60.0, -0.35555, 0.80956, 8.4511, -76.33, 307.21, -594.16, 447.87),
    6: (4.2188, 0.14957, -0.07123, 2.7423, -12.48, 34.176, -47.353, 28.473),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8791, 0.5585, 1.6337),  # 1
    (2.5988, 0.7737, None),
    (-0.6775, 0.28, 1.6337),
    (1.3727, 0.3675, None),
    (-2.6756, 0.2919, 1.616),  # 5
    (-1.7849, 0.05, None),
    (-2.2406, 0.5082, 1.82),
    (-1.0173, -0.3912, None),
    (0.0, 0.0, None),  # 9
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
