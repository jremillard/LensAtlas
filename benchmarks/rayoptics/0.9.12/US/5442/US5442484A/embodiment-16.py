"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (199.700459, -9.63286e-08, 4.70225e-11, 6.68325e-15, 7.36259e-18),
    16: (-1000.0, 3.33081e-07, 3.43574e-11, 2.93414e-14, 4.49826e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (257.41023, 12.84, 1.6968),  # 1
    (1130.80334, 0.1, None),
    (179.27669, 2.8, 1.61293),
    (61.14283, 20.93, None),
    (318.65098, 2.8, 1.63854),  # 5
    (70.92954, 95.0, None),
    (615.0236, 8.0, 1.80518),
    (-133.53002, 14.15, None),
    (0.0, 61.07, None),
    (-60.41649, 2.8, 1.80518),  # 10
    (149.20663, 22.88, 1.713),
    (-58.65602, 0.1, None),
    (128.37404, 19.03, 1.6779),
    (-152.80432, 0.1, None),
    (-722.06424, 3.0, 1.49154),  # 15
    (-6019.57696, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.48932, None),  # 18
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
