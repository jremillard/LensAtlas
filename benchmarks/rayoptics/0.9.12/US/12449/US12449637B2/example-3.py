"""Miniature camera lens, 3 elements, 1.21 mm, f/0.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.2858, 0.46769, 0.17975, -2.1171, 4.6315, -5.1227, 2.8771, -0.64897),
    2: (-5.1736, 0.2396, 7.6178, -47.582, 152.27, -268.89, 248.64, -93.59),
    4: (3.9165, 0.33971, 1.972, -23.0, 89.129, -179.3, 183.56, -76.47),
    5: (-0.41531, -0.041272, -0.54701, 2.8648, -6.15, 6.7829, -3.7949, 0.84811),
    6: (-16.841, 0.65187, -2.4944, 3.9204, -4.9051, 7.1966, -8.6139, 4.0263),
    7: (-0.36194, -0.23201, -0.95043, 1.9239, -1.7797, 0.35947, 0.40042, -0.19571),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-0.788, 0.248, 1.64),  # 1
    (-0.902, 0.253, None),
    (0.0, -0.043, None),
    (3.644, 1.576, 1.67),
    (-1.223, 0.176, None),  # 5
    (1.009, 0.382, 1.64),
    (0.93, 0.3, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.253, None),  # 9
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
