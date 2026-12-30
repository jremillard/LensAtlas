"""Dot projector lens, 3 lenses, 3.7 mm, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.735, -0.74, 6.7, -38.6, 126.0, -151.0),
    2: (0.738, -1.33, 11.0, -93.2, 412.0, -650.0),
    3: (0.044, -5.13, -17.4, 225.0, -555.0, 1010.0),
    4: (16.802, -3.34, 12.3, -14.9, 37.0, -197.0),
    5: (40.038, 0.0457, -0.5, 0.975, -0.671, 0.138),
    6: (-0.203, 0.0532, -0.0818, -0.00435, 0.117, -0.0203),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.663, 0.428, 1.616),  # 1
    (1.595, 0.705, None),
    (-0.596, 0.2, 1.507),
    (2.063, 0.703, None),
    (54.356, 0.573, 1.616),  # 5
    (-1.067, 0.35, None),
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
