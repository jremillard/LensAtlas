"""Miniature camera lens, 3 elements, 2.93 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.15944, -0.052788, 0.0084006, -0.45196, 0.56291, -1.1091, 0.0),
    2: (0.0, -0.10051, -0.41312, 1.606, -6.6678, 8.7427, 0.0),
    4: (0.35249, -0.12622, 0.57672, -1.1376, 4.069, -13.669, 15.263),
    5: (1.9623, -0.37487, 1.0474, -0.97938, 0.42627, 0.3653, -0.34007),
    6: (-4.0891, -0.23101, 0.16527, -0.064175, 0.009487, 0.0012034, -0.00046992),
    7: (-2.2901, -0.2907, 0.18767, -0.082304, 0.017383, -0.00070247, -0.0002982),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.286, 0.493, 1.544),  # 1
    (100.0, 0.011, None),
    (0.0, 0.458, None),
    (-1.147, 0.606, 1.607),
    (-2.449, 0.342, None),  # 5
    (0.963, 0.459, 1.544),
    (1.083, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.512, None),  # 9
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
