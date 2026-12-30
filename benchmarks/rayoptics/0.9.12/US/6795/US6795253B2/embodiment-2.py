"""Camera lens, 4 elements, 1 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.437886, -0.05096744, -3.672974, 129.0241, -532.8737),
    2: (1.712599, 2.265553, 25.43207, 340.0884, 670.3048),
    4: (-12.679, -6.86553, 30.71079, -65.85477, 911.5346),
    5: (-0.128008, 0.2298116, 31.09354, -311.7176, 1225.756),
    6: (-10.30079, 3.021589, -21.06266, 62.82047, -66.14596),
    7: (-0.661179, -0.2092383, -13.28609, 44.55271, -51.51744),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.5313, 0.17879, 1.755826),  # 1
    (0.8994, 0.10547, None),
    (0.0, 0.167, None),
    (-0.6317, 0.40124, 1.614677),
    (-0.4395, 0.09181, None),  # 5
    (0.7177, 0.19099, 1.508692),
    (0.5373, 0.22354, None),
    (0.0, 0.11177, 1.516329),
    (0.0, 0.09190498, None),  # 9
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
