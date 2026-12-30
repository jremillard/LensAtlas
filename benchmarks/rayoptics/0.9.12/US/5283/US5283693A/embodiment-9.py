"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (26.505, 55.168089),
    2: (12.817, 67.636545),
    3: (3.5, 83.665707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.5505e-05, 8.3879e-08, -2.4127e-09, 2.3757e-11, -8.0847e-14),
    4: (0.0, -1.1854e-05, 5.3054e-08, -1.4796e-09, 1.2514e-11, -5.1061e-14),
    5: (0.0, -1.1644e-06, 8.2535e-08, -1.6456e-09, 1.5146e-11, -6.1958e-14),
    7: (0.0, -2.2564e-05, 2.8631e-08, 4.071e-10, 9.4855e-12, 4.3296e-14),
    8: (0.0, 1.8334e-05, -5.5751e-08, 1.8495e-10, 2.0056e-11, 2.5087e-14),
    9: (0.0, -1.3083e-05, -3.1645e-07, 6.3373e-10, -1.0362e-12, -2.6952e-14),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-380.567, 1.459, 1.7856),  # 1
        (16.256, 6.026, None),
        (45.168, 3.215, 1.70055),
        (-123.671, d4, None),
        (18.125, 5.359, 1.58913),  # 5
        (-207.705, 5.668, None),
        (-56.432, 3.056, 1.84666),
        (88.57, 3.0, None),
        (-26.323, 2.781, 1.5168),
        (-16.275, d10, None),  # 10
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
