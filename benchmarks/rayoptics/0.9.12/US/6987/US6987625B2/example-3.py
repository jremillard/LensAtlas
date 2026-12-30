"""Camera lens, 3 elements, 6.12 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-0.9857, 0.02014431, 0.0090746559),
    2: (6.7169, 0.0097180732, 0.0082112836),
    3: (8.0272, -0.017627963, 0.0062161439),
    4: (-2.296, -0.03125705, 0.0023536937),
    5: (-0.6326, -0.0017943021, -0.0039646608),
    6: (0.0, -0.015153272, -0.00018413849),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.898, 1.25, 1.525),  # 1
    (4.753, 0.63, None),
    (-3.544, 1.77, 1.525),
    (-1.666, 0.59, None),
    (-1.932, 0.76, 1.585),  # 5
    (-12.54, 0.9, None),
    (0.0, 0.5, 1.517),
    (0.0, 0.6997583, None),  # 8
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
