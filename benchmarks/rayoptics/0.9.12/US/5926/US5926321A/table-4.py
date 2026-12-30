"""Eyepiece, 6 elements, 21.19 mm, f/3.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-23.67701, -4.2937e-06, 1.188588e-07, 6.350464e-11, -1.612995e-12),
    6: (-348761.3, -2.130919e-05, 6.640323e-08, 2.901398e-10, -1.584292e-12),
    7: (612.7471, 5.684473e-05, 1.589315e-07, -1.886907e-09, 2.727891e-12),
    8: (-3.123111, 9.579332e-05, 5.536085e-08, -1.591694e-09, 2.295459e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, None),  # 1
    (-66.38709, 1.181056, 1.84666),
    (-87.12748, 4.872591, 1.88067),
    (-23.58734, 0.1997949, None),
    (-81.32221, 1.2532, 1.84666),  # 5
    (-1026.751, 0.1964757, None),
    (499.0782, 1.29165, 1.816),
    (-62.94417, 0.1969382, None),
    (28.96059, 16.88361, 1.883),
    (-44.28579, 1.260425, 1.92286),  # 10
    (27.88903, 8.843154, None),  # 11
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
