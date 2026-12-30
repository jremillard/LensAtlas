"""Disc objective of two lenses, NA 0.87, 1.724 mm, table 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 1
EPD = 0.086  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.197701, -0.00651357, -0.00160952, -0.000178084, -0.000123607, 5.6074e-05, -1.53752e-05),
    2: (-2844.414929, 0.00214002, -0.00060461, 0.000185228, -2.15933e-05, 0.00012064, -1.08143e-05),
    3: (-0.111875, 0.00734171, -0.00012069, 0.0156026, -0.0300969, 0.0003673, -0.00297252),
    4: (-963.993459, -0.0255448, -0.203457, -1.90844, 57.3442, -4.7731e-15, -1.61324e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.90713, 1.572909, 1.494122),  # 1
    (-56.67697, 0.536935, None),
    (1.11205, 1.351409, 1.587007),
    (-9.43955, 0.1, None),
    (0.0, 0.1, 1.533),  # 5
    (0.0, 0.0, None),  # 6
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:2], first=1))
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
