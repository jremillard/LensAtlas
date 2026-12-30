"""Eyepiece, 6 elements, 20.34 mm, f/3.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (3.441909, -3.180804e-06, 1.753093e-07, -7.02822e-12, -1.691404e-12),
    6: (-111184.3, -1.82769e-05, 5.589404e-08, 2.608762e-10, -1.370104e-12),
    7: (290.0141, 7.884213e-05, 1.215767e-07, -1.897368e-09, 2.423454e-12),
    8: (-1.460662, 0.0001203769, 3.057535e-08, -1.494202e-09, 1.6902e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.39113, None),  # 1
    (-208.7158, 1.199669, 1.84666),
    (-118.2313, 5.233134, 1.883),
    (-26.51666, 0.2989844, None),
    (-75.38358, 1.16401, 1.92286),  # 5
    (-942.2735, 0.2999439, None),
    (355.1, 1.400586, 1.8155),
    (-51.31939, 0.2978106, None),
    (29.42538, 14.87237, 1.88067),
    (-49.11078, 2.006771, 1.9525),  # 10
    (24.54793, 7.880092, None),  # 11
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
