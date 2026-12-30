"""Zoom lens, 7 elements, 39.132 to 101.772 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (15.64, 6.988499),
    2: (7.53, 30.149537),
    3: (2.5, 67.50929),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.68447, 8.48262e-06, 1.45104e-08, 1.88716e-09, 8.30577e-11),
    10: (-80.53784, 1.51047e-05, 2.25699e-07, -1.88068e-09, 2.59669e-12),
    11: (-0.06054, -1.61761e-06, 7.18922e-08, -1.01346e-09, -7.81925e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.467, 2.24, 1.56732),  # 1
        (58.122, 1.27, None),
        (-17.648, 1.5, 1.835),
        (15.043, 0.1, None),
        (14.122, 4.08, 1.58913),  # 5
        (-19.856, 1.62, None),
        (100.2, 2.94, 1.58313),
        (-19.697, 0.5, None),
        (0.0, d9, None),
        (-110.33, 3.12, 1.702),  # 10
        (-23.73, 2.92, None),
        (-13.632, 1.5, 1.7433),
        (-342.932, 2.43, None),
        (-25.042, 1.8, 1.48749),
        (-49.937, d15, None),  # 15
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
