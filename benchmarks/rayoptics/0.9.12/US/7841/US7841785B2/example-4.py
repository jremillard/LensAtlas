"""Miniature camera lens, 4 elements, 2.979 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0178, -0.00299, 0.101, -0.00696, -0.367, -0.439, 3.39),
    4: (6.32, 0.117, 0.215, 0.17, 1.01, 0.913, -3.45),
    5: (-45.2, -0.0705, -0.0274, -0.00945, 0.00267, 0.00676, 0.00296),
    8: (-9.45, -0.0351, -0.00732, -0.0125, 0.00177, -0.000639, 0.000211),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.934, 0.362, 1.4875),  # 1
    (0.0, 0.427, 1.6886),
    (0.0, 0.074, 1.6889),
    (2.194, 0.726, None),
    (4.356, 0.124, 1.5305),  # 5
    (0.0, 0.362, 1.6886),
    (0.0, 0.619, 1.5305),
    (6.134, 0.753, None),  # 8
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
