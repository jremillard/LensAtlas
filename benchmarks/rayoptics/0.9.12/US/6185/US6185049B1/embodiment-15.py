"""Zoom lens, 5 elements, 22.7 to 89 mm, f/6 to 11.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (3.117, 7.656, 7.397303),
    2: (7.986, 2.786, 29.649618),
    3: (9.851, 0.921, 57.979755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, -0.0030333905, -0.0001029978, 2.3497966e-05, -3.1214829e-06, 1.4925355e-07, 0.0, 0.0),
    7: (0.0, -0.0016591999, -9.3675085e-05, 2.6326282e-05, -2.8668999e-06, 1.242951e-07, 0.0, 0.0),
    10: (-21.1153, -0.0011386614, 3.3135709e-05, -6.7211876e-07, 1.2186154e-08, -2.3028968e-10, 3.0093585e-12, -1.5889185e-14),
    11: (0.0, -0.00038680196, 4.3958235e-06, 1.7112179e-07, -8.1088683e-09, 1.4481787e-10, 1.2505028e-12, -4.3356942e-15),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-65.0, 1.0, 1.84666),  # 1
        (-296.009, 0.35, None),
        (9.523, 2.3, 1.48749),
        (23.559, d4, None),
        (0.0, 1.05, None),  # 5
        (0.0, 1.0, 1.522),
        (13.27, 1.3, None),
        (-42.475, 2.2, 1.6779),
        (-6.369, d9, None),
        (-14.136, 0.95, 1.76683),  # 10
        (38.445, d11, None),  # 11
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
