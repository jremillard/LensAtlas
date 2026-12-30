"""Miniature camera lens, 3 elements, 1.16 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-55.472, -0.48228, -5.237, 14.252, 0.0, 0.0, 0.0),
    2: (-22.584, -2.588, 9.9413, -2.8688, 0.0, 0.0, 0.0),
    4: (-1.933, -1.378, -12.585, -466.97, 16829.0, -94560.0, 0.0),
    5: (-12.134, -15.378, 188.95, -1780.8, 10315.0, -22990.0, 0.0),
    6: (-0.90117, -4.6457, 16.834, -51.818, 90.692, -58.273, -14.871),
    7: (-4.832, -1.3271, 2.8468, -5.8304, 4.0911, 5.2831, -7.3697),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.746, 0.318, 1.535),  # 1
    (-1.07, 0.02, None),
    (0.0, 0.247, None),
    (-0.394, 0.2, 1.607),
    (-0.38, 0.154, None),  # 5
    (0.542, 0.17, 1.64),
    (0.451, 0.25, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.403, None),  # 9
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
