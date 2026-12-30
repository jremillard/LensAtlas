"""Projection lens, 11 elements, 8.368 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.42  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.821, 6.86704e-06, -2.84461e-09, 1.50993e-12, -1.94e-16),
    2: (-0.801, 6.0171e-06, -3.21297e-09, 9.1878e-13, -1.67004e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (256.842, 8.0, 1.49018),  # 1
    (256.842, 0.6, None),
    (60.393, 3.5, 1.7859),
    (25.271, 9.25, None),
    (66.247, 3.0, 1.834),  # 5
    (22.532, 12.1, None),
    (-46.803, 2.5, 1.7859),
    (100.989, 3.01, None),
    (48.807, 2.12, 1.84666),
    (31.833, 18.0, 1.60342),  # 10
    (-42.353, 57.42, None),
    (48.347, 3.0, 1.84666),
    (490.773, 13.66, None),
    (0.0, 13.12, None),
    (-18.87, 1.35, 1.84666),  # 15
    (29.279, 6.64, 1.48749),
    (-19.773, 0.3, None),
    (57.642, 6.0, 1.48749),
    (-28.187, 0.3, None),
    (102.647, 4.26, 1.68893),  # 20
    (-68.56, 11.0, None),
    (0.0, 23.0, 1.51633),
    (0.0, 2.75, None),
    (0.0, 3.0, 1.51633),
    (0.0, 0.026989, None),  # 25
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
