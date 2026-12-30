"""Ultra wide projection lens with a curved mirror, 6.292 mm, F/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.9617, -2.21228e-08, 1.19295e-12, -1.00952e-17, 0.0),
    3: (-16.60312, -1.23716e-08, 2.15739e-13, 5.17424e-18, -1.41079e-22),
    4: (2.9617, -2.21228e-08, 1.19295e-12, -1.00952e-17, 0.0),
    6: (-1.79485, 8.17503e-06, -2.46046e-09, 2.68911e-12, -2.33695e-15),
    16: (0.0, -4.75118e-06, 7.45378e-10, -2.22092e-11, 5.37937e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -185.008, "mirror"),  # 1
    (-428.258, -15.0, 1.49744),
    (-223.054, 15.0, "mirror"),
    (-428.258, 96.743, None),
    (84.086, 5.024, 1.5251),  # 5
    (26.998, 23.816, None),
    (-114.999, 2.945, 1.84666),
    (62.868, 84.694, None),
    (645.654, 7.709, 1.834),
    (-249.064, 3.449, None),  # 10
    (200.243, 10.0, 1.834),
    (-1494.025, 50.192, None),
    (63.194, 5.323, 1.713),
    (73.458, 54.217, None),
    (0.0, 9.565, None),  # 15
    (-112.377, 1.166, 1.8016),
    (113.837, 0.398, None),
    (35.191, 3.325, 1.80518),
    (32.692, 2.729, None),
    (49.957, 13.519, 1.497),  # 20
    (-36.811, 0.1, None),
    (-213.919, 7.251, 1.8061),
    (51.043, 3.021, None),
    (68.827, 11.799, 1.497),
    (-71.273, 24.218, None),  # 25
    (86.839, 10.539, 1.497),
    (-72.559, 5.0, None),
    (0.0, 35.5, 1.5168),
    (0.0, 23.0, 1.84666),
    (0.0, 1.0, 1.4601),  # 30
    (0.0, 0.7, 1.5168),
    (0.0, 1.872972, None),  # 32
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
