"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.08539, 0.21454, -0.67874, 0.71918),
    3: (-3.2699, -0.094083, 0.021539, -0.0047321, 0.0061547),
    4: (11.3618, -0.025013, -0.017135, 0.024028, -0.0025184),
    5: (-8.0182, -0.064582, 0.044917, -0.018056, 0.0015135),
    6: (0.0, -0.072737, 0.067906, -0.018897, 0.00025877),
    7: (-2.9885, -0.045662, 0.00042454, 0.0069167, -0.0011382),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-11.15, 1.7182, 1.52542),
    (-0.7398, 0.1176, None),
    (-5.1048, 0.6, 1.70514),
    (0.963, 0.4287, None),  # 5
    (52.7268, 1.1705, 1.65156),
    (-1.7038, 1.0, None),
    (0.0, 1.5, 1.51633),
    (0.0, 0.5257, None),  # 9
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
