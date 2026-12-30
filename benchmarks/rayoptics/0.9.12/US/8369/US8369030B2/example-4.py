"""Camera lens, 8 elements, 6 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (-0.4, -0.000408087, -9.12948e-06, -1.55692e-07, -3.07007e-09, -3.615e-11, 2.1958e-14, 8.93836e-15, -1.95337e-15),
    14: (0.0, -0.000275989, 1.94315e-06, -1.43531e-07, 1.93052e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (29.553, 1.2, 1.497),  # 1
    (7.7, 2.03, None),
    (14.657, 1.2, 1.51633),
    (4.969, 9.79, None),
    (18.605, 1.78, 1.804),  # 5
    (-45.719, 6.16, None),
    (0.0, 3.5, None),
    (300.0, 2.22, 1.497),
    (-7.249, 1.17, 1.69895),
    (-26.903, 0.2, None),  # 10
    (14.941, 1.0, 1.65412),
    (9.545, 2.92, 1.497),
    (-20.274, 2.8, None),
    (19.014, 1.5, 1.51633),
    (-2135.582, 6.82, None),  # 15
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
