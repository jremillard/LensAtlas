"""Dot projector lens, 3 lenses, 4.4799 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 6  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.3022, 0.70854, -0.93961, -1.2096, 12.898, -34.832, 45.418, -27.5),
    2: (32.459, -0.13635, 0.4774, -7.0429, 36.605, -96.541, 120.5, -59.888),
    3: (-18.394, -3.7623, 19.675, 21.081, -4327.5, 62773.0, -387710.0, 895650.0),
    4: (-89.439, -0.42017, 5.1486, -15.594, -428.69, 6544.4, -35121.0, 66734.0),
    5: (-9.4067, -0.041194, 0.060217, -0.27462, 1.6378, -3.8851, 4.4619, -1.9172),
    6: (-0.30445, -0.0032066, -0.10813, 0.72442, -2.5574, 5.0877, -5.1876, 2.172),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.962418, 0.484, 1.6337),  # 1
    (4.433624, 0.936, None),
    (-0.96607, 0.216, 1.9638),
    (11.10019, 0.836, None),
    (-2.96312, 0.488, 1.9638),  # 5
    (-1.22862, 399.744, None),  # 6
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
