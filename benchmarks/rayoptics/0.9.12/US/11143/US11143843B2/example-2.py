"""Dot projector lens, 2 lenses, 3.13 mm, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.6149, -0.066061, 0.10707, -5.2668, 33.949, -123.15, 223.54, -169.54),
    2: (-4.5433, 0.64678, -3.78, 110.27, -1600.6, 12745.0, -52495.0, 87013.0),
    3: (2.8479, -0.047767, -0.23954, 0.39808, -17.446, 145.17, -774.84, 67.842),
    4: (-0.0591, -0.0028044, 0.0015669, -0.038248, 0.13579, -0.29681, 0.31658, -0.13674),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1529, 1.1969, 1.79),  # 1
    (1.578, 0.5031, None),
    (-0.9235, 1.2, 1.76),
    (-1.0068, 0.05, None),
    (0.0, 1000.0, None),  # 5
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
