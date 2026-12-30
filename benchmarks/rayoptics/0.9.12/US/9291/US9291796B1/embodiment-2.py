"""Miniature camera lens, 4 elements, 2.392 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-29.4, 1.51, -6.99, 22.3, -38.3, 24.9, 0.0),
    2: (42.1, -0.268, -1.23, 7.1, -12.2, 6.25, 0.0),
    3: (50.9, -0.312, -1.69, 9.16, -14.5, 7.0, 0.0),
    4: (3.21, 0.077, -0.796, 2.89, -3.34, 1.39, 0.0),
    5: (6.87, 0.296, -0.431, 0.682, -0.632, 0.286, 0.0),
    6: (-4.33, -0.245, 0.351, -0.393, 0.419, -0.166, 0.0),
    7: (-0.49, -0.371, 0.136, 0.00472, -0.0103, 0.00155, -1.3e-05),
    8: (-4.72, -0.171, 0.0771, -0.0246, 0.00365, -0.00013, -2.68e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.28741, 0.467, 1.545),  # 1
    (6.88005, 0.047, None),
    (5.26402, 0.247, 1.651),
    (2.51243, 0.351, None),
    (-2.76167, 0.603, 1.545),  # 5
    (-0.6917, 0.093, None),
    (2.17796, 0.366, 1.545),
    (0.6144, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.437, None),  # 10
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
