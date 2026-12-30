"""Camera lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    2: (-0.57, 9.9719e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (214.393, 6.161, 1.63246),  # 1
    (49.452, 31.626, None),
    (324.095, 9.858, 1.80411),
    (65.635, 62.02, 1.66755),
    (-102.654, 8.215, 1.58913),  # 5
    (-774.419, 0.411, None),
    (131.479, 36.555, 1.56883),
    (-5039.657, 15.813, None),
    (253.995, 32.037, 1.67003),
    (-176.61, 10.268, 1.7847),  # 10
    (133.906, 10.884, None),
    (-361.549, 12.322, 1.60311),
    (-96.53, 0.821, None),
    (4517.619, 11.09, 1.58913),
    (-227.13, 0.411, None),  # 15
    (636.648, 8.625, 1.56384),
    (-817.92, 158.852, None),  # 17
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
