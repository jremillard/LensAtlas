"""Dot projector lens, 3 lenses, 4.2 mm, NA 0.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.715, -0.458, 4.93, -19.8, 40.6, -35.2),
    2: (2.226, -0.859, 4.69, -29.5, 68.1, -58.8),
    3: (-2.965, -8.18, 19.6, -191.0, 1320.0, 0.0),
    4: (-46.31, -2.03, 11.2, -17.9, 99.5, -295.0),
    5: (-78.787, -0.00553, -0.101, 0.0538, 0.322, -0.273),
    6: (-0.263, 0.022, 0.0387, -0.158, 0.207, -0.03),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.647, 0.524, 1.616),  # 1
    (1.412, 0.592, None),
    (-0.726, 0.17, 1.616),
    (1.232, 0.773, None),
    (21.774, 0.641, 1.616),  # 5
    (-1.054, 0.4, None),
    (0.0, 300.0, None),  # 7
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
