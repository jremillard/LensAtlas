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
    1: (13.885892, 5.21648e-06, -3.9818e-09, 2.35195e-12, -2.44395e-16),
    2: (-0.237274, 4.99628e-06, -6.54919e-09, 6.18932e-12, -1.94218e-15),
    17: (-30.0, 4.38037e-06, -1.68442e-08, -1.56713e-12, 1.08017e-14),
    18: (30.0, 4.98639e-06, -6.74091e-09, -9.09031e-12, 1.59715e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (146.25448, 6.51, 1.49091),  # 1
    (125.88423, 0.3, None),
    (81.93874, 2.0, 1.6968),
    (33.52539, 8.41, None),
    (100.54363, 2.0, 1.61293),  # 5
    (51.76156, 0.3, None),
    (54.34585, 2.0, 1.63854),
    (36.99495, 55.0, None),
    (42.95287, 5.0, 1.80518),
    (357.98313, 0.3, None),  # 10
    (0.0, 25.96, None),
    (-34.07663, 2.0, 1.80518),
    (30.20282, 12.58, 1.713),
    (-67.53304, 0.5, None),
    (50.9684, 15.0, 1.6968),  # 15
    (-71.79149, 0.3, None),
    (81.3139, 3.62, 1.49091),
    (410.23742, 6.0, None),
    (0.0, 38.0, 1.5168),
    (0.0, 9.149712, None),  # 20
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
