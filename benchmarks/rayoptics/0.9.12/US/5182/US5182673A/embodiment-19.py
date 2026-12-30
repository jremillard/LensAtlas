"""Zoom lens, 9 elements, 36.505 to 102.021 mm, f/2.91 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (30.256, 7.09803),
    2: (11.837, 16.96017),
    3: (0.8, 33.47408),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.645038, -8.0792e-06, -7.31451e-08, 9.16236e-11, -3.05563e-12),
    15: (-0.578376, -1.276679e-05, -4.9892e-08, 1.34934e-10, -8.57869e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-91.278, 0.8, 1.883),  # 1
        (37.452, 2.245, None),
        (42.209, 3.274, 1.84666),
        (244.847, d4, None),
        (18.173, 5.024, 1.48749),  # 5
        (-128.963, 1.079, None),
        (0.0, 0.8, None),
        (20.967, 3.407, 1.53113),
        (-159.08, 0.263, None),
        (-78.43, 3.364, 1.883),  # 10
        (14.656, 3.66, 1.497),
        (-93.568, 16.343, None),
        (91.451, 2.314, 1.62536),
        (-144.274, 5.281, None),
        (-13.015, 0.8, 1.755),  # 15
        (146.204, 4.091, 1.84666),
        (-57.719, d17, None),  # 17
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
