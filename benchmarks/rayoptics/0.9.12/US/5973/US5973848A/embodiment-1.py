"""Projection lens, 9 elements, 20.1 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (14.049951, 5.11784e-06, -3.24162e-09, 1.73489e-12, -2.19309e-16),
    2: (-0.947031, 4.90511e-06, -4.46777e-09, 3.04698e-12, -6.36315e-16),
    17: (-30.0, 2.13445e-06, -1.13398e-08, -1.10003e-12, 6.2664e-15),
    18: (30.0, 4.20107e-06, -3.3876e-09, -5.29001e-12, 8.78067e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (144.53758, 6.52, 1.49091),  # 1
    (124.56847, 0.3, None),
    (80.12001, 2.0, 1.6968),
    (33.49008, 8.37, None),
    (97.73254, 2.0, 1.61293),  # 5
    (54.64791, 0.3, None),
    (57.54407, 2.0, 1.63854),
    (37.18815, 55.0, None),
    (40.36627, 2.83, 1.80518),
    (253.86377, 0.3, None),  # 10
    (0.0, 25.92, None),
    (-32.91364, 2.0, 1.80518),
    (30.11748, 12.65, 1.713),
    (-63.30667, 0.5, None),
    (49.75426, 14.43, 1.6968),  # 15
    (-75.75062, 0.3, None),
    (88.037, 2.9, 1.49091),
    (676.25798, 6.0, None),
    (0.0, 38.0, 1.5168),
    (0.0, 9.145628, None),  # 20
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
