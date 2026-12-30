"""Camera lens, 12 elements, 49.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.132e-06, 4.95e-10, -1.325e-13, 6.213e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-290.07, 4.0, 1.48751),
    (50.119, 16.2, None),
    (-122.32, 7.5, 1.75528),
    (-70.795, 11.7, None),  # 5
    (-52.708, 4.1, 1.65416),
    (-658.79, 1.3, None),
    (434.01, 18.0, 1.52875),
    (-60.43, 0.3, None),
    (78.863, 15.4, 1.49702),  # 10
    (-196.68, 10.361, None),
    (46.639, 16.7, 1.72005),
    (-143.3, 4.0, 1.65416),
    (103.66, 1.0, None),
    (92.48961, 4.0, 1.71743),  # 15
    (31.623, 9.32, None),
    (0.0, 7.0, None),
    (-31.851, 4.0, 1.67276),
    (114.65, 3.56, None),
    (-170.31, 7.3, 1.74104),  # 20
    (-47.315, 0.2, None),
    (202.42, 7.5, 1.52857),
    (-74.452, 0.2, None),
    (69.783, 10.4, 1.49702),
    (-82.937, 36.004, None),  # 25
    (0.0, -0.021573, None),  # 26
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
