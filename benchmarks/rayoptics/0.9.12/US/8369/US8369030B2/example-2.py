"""Camera lens, 8 elements, 6 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (-0.4, -0.000407064, -9.23532e-06, -7.96701e-08, -3.61167e-09, -3.615e-11, 2.1958e-14, 8.93836e-15, -1.95337e-15),
    14: (0.0, -0.00035807, 5.60374e-07, -1.61334e-07, 1.41953e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (61.051, 1.2, 1.497),  # 1
    (9.754, 1.33, None),
    (16.3, 1.2, 1.51633),
    (4.933, 9.5, None),
    (18.712, 1.77, 1.816),  # 5
    (-49.78, 6.07, None),
    (0.0, 4.08, None),
    (-42.553, 2.22, 1.497),
    (-6.63, 1.0, 1.69895),
    (-16.691, 0.2, None),  # 10
    (12.097, 1.0, 1.72825),
    (9.318, 3.08, 1.497),
    (-26.148, 3.87, None),
    (16.494, 1.5, 1.51633),
    (132.16, 5.71, None),  # 15
    (0.0, 1.5, 1.5),
    (0.0, 0.6, None),  # 17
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
