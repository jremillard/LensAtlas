"""Infrared lens with strong barrel distortion, 102 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-0.069, 3.87e-08, -5.1e-11),
    5: (17.584, 7.44e-08, -2.52e-11),
    7: (-528.22, 1.56e-08, -1.35e-11),
    9: (-53.168, 1.85e-08, -3.66e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (84.23, 4.068, 4.003),  # 1
    (128.487, 52.2, None),
    (249.115, 2.034, 4.003),
    (48.027, 30.368, None),
    (116.812, 3.543, 4.003),  # 5
    (578.351, 19.447, None),
    (137.129, 3.27, 4.003),
    (11710.466, 18.266, None),
    (-14.77, -0.951, 4.003),
    (35.674, -0.433, None),  # 10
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
