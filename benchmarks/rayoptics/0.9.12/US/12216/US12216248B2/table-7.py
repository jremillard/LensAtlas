"""Miniature camera lens, 3 elements, 0.87 mm, f/2.244. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.043  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-34.9089, 0.17942, -0.20241, 0.15448, -0.079812, 0.027276, -0.0058813, 0.0007252, -3.914e-05),
    2: (-0.6628, 0.01123, -1.3452, 12.864, -60.44, 152.34, -215.46, 160.8, -49.184),
    3: (-1.4924, -0.35729, 1.8138, -7.7225, 21.908, -37.008, 33.322, -12.183, 0.0),
    4: (58.8315, 0.40262, -3.9331, 43.198, 178.98, -6424.3, 44720.0, -104750.0, 0.0),
    6: (2.8816, -0.36148, 8.5865, -85.693, 545.32, -2034.0, 4049.7, -3317.0, 0.0),
    7: (-0.8899, 0.1198, -0.21444, 2.002, -5.4811, 8.401, -4.0236, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.1652, 0.4104, 1.54),  # 1
    (0.6997, 0.3349, None),
    (0.971, 1.1171, 1.67),
    (5.9787, 0.1, None),
    (0.0, 0.1322, None),  # 5
    (4.5456, 0.8734, 1.55),
    (-0.708, 0.1747, None),
    (0.0, 0.21, 1.52),
    (0.0, 1.0768, None),  # 9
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
