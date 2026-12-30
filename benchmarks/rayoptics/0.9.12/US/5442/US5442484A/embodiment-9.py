"""Projection television lens with gap for a mirror, 41.02 mm F/4.5, embodiment 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (101.211102, 2.53221e-08, 6.66013e-11, 9.25652e-15, 7.2083e-18),
    16: (-2000.0, 3.89066e-07, 4.57664e-11, 3.61257e-14, 4.44744e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (209.28882, 18.0, 1.6968),  # 1
    (740.90423, 0.2, None),
    (190.31778, 5.0, 1.61293),
    (59.32194, 21.02, None),
    (338.4294, 4.0, 1.63854),  # 5
    (69.6394, 95.0, None),
    (320.8946, 14.0, 1.69894),
    (-110.81612, 3.3, None),
    (0.0, 55.46, None),
    (-60.17964, 10.83, 1.84666),  # 10
    (162.6294, 26.0, 1.6968),
    (-59.95669, 0.2, None),
    (126.5612, 23.0, 1.62299),
    (-141.09431, 0.2, None),
    (-515.53888, 3.0, 1.49154),  # 15
    (-1317.55068, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.38207, None),  # 18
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
