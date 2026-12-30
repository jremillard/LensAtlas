"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.9371, -0.014317, -0.0013226, -0.002364, 0.0),
    4: (0.0, -0.0023264, 0.012597, -0.0018873, 0.0),
    6: (-100.4964, 0.039089, -0.0085671, 0.0010117, 0.0),
    7: (-3.409, 0.00033244, 0.0018051, 4.5537e-06, 0.0),
    8: (-3.0523, -0.0075482, -0.0029533, 0.0006836, -3.5377e-05),
    9: (-2.5972, -0.013548, 3.9581e-05, 8.7152e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (3.8968, 0.9226, 1.52542),
    (-3.9948, 0.2, None),
    (43.0601, 0.6, 1.58423),
    (2.6728, 0.6191, None),  # 5
    (-5.8315, 1.0602, 1.52542),
    (-2.6881, 0.2, None),
    (1.583, 0.8481, 1.52542),
    (1.331, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2, None),  # 11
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
