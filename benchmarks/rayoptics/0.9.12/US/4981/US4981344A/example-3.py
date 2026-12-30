"""Symmetric wide-angle copying lens, 140 mm F/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.3312e-08, 4.0841e-12, 7.925e-16, 1.1093e-16, 0.0),
    2: (0.0, 1.2169e-18, 4.9885e-19, 7.0215e-20, 5.5175e-17, 2.5278e-19),
    16: (0.0, -1.2169e-18, -4.9885e-19, -7.0215e-20, -5.5175e-17, -2.5278e-19),
    17: (0.0, 4.3312e-08, -4.0841e-12, -7.925e-16, -1.1093e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-289.649, 2.328, 1.59551),  # 1
    (269.528, 1.394, None),
    (30.647, 7.084, 1.765),
    (57.742, 1.996, None),
    (39.502, 2.131, 1.683),  # 5
    (23.066, 3.101, None),
    (59.905, 4.336, 1.717),
    (131.097, 4.207, None),
    (0.0, 4.207, None),
    (-131.097, 4.336, 1.717),  # 10
    (-59.905, 3.101, None),
    (-23.066, 2.131, 1.683),
    (-39.502, 1.996, None),
    (-57.742, 7.084, 1.765),
    (-30.647, 1.394, None),  # 15
    (-269.528, 2.328, 1.59551),
    (289.649, 255.827, None),  # 17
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
