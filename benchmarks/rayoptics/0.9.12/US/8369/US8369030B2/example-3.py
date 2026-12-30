"""Camera lens, 8 elements, 6 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (-0.4, -0.000372757, -5.62333e-06, -2.23363e-07, -7.20448e-10, -3.615e-11, 2.1958e-14, 8.93836e-15, -1.95337e-15),
    14: (0.0, -0.000307134, 2.41618e-06, -1.97489e-07, 2.81138e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (29.27, 1.2, 1.497),  # 1
    (8.686, 1.93, None),
    (16.3, 1.3, 1.51633),
    (4.996, 10.82, None),
    (18.093, 1.74, 1.816),  # 5
    (-65.958, 6.33, None),
    (0.0, 3.5, None),
    (-117.284, 2.16, 1.497),
    (-7.276, 1.08, 1.69895),
    (-20.437, 0.2, None),  # 10
    (12.38, 1.0, 1.72825),
    (9.073, 2.73, 1.497),
    (-34.716, 3.41, None),
    (17.213, 1.5, 1.51633),
    (198.652, 6.29, None),  # 15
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
