"""Wide-angle lens, 9 elements, 1.693 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    7: (9.3788, 0.0002398, -4.7141e-06),
    16: (-20.43, -0.00078752, -3.6927e-05),
    17: (-0.8149, 0.00062717, -4.9594e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.286, 1.0, 1.816),  # 1
    (7.233, 2.718, None),
    (13.882, 0.9, 1.816),
    (5.01, 2.514, None),
    (54.194, 0.8, 1.8061),  # 5
    (5.32, 1.019, None),
    (14.907, 3.0, 1.92286),
    (-6.286, 0.9, 1.83481),
    (-45.046, 4.281, None),
    (6.436, 1.0, 1.59282),  # 10
    (-7.721, 0.0, None),
    (0.0, 1.321, None),
    (-3.875, 0.7, 1.92286),
    (16.046, 1.758, 1.6935),
    (-7.926, 0.1, None),  # 15
    (13.584, 2.6, 1.72903),
    (-4.788, 1.0, None),
    (0.0, 1.8, 1.51633),
    (0.0, 3.0, None),  # 19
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
