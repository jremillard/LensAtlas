"""Miniature camera lens, 3 elements, 3.507 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (50.0, 0.0056767, 0.0035339, -0.001679, 0.00018541),
    2: (14.652, 0.029585, 0.0049258, -0.006837, 0.0021683),
    4: (0.4877, -0.07914, -0.047628, 0.048397, -0.11082),
    5: (-2.0, -0.010074, -0.10146, 0.069391, -0.022979),
    6: (1.1028, -0.038111, 0.0040875, 0.002779, -0.0024091),
    7: (-7.0, -0.045478, 0.020696, -0.0067145, 0.00063538),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (68.391, 0.872, 1.53048),  # 1
    (-6.304, 0.938, None),
    (0.0, 0.5, None),
    (-3.703, 1.649, 1.53048),
    (-0.852, 0.1, None),  # 5
    (11.946, 0.7, 1.5834),
    (1.225, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.7531624, None),  # 9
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
