"""Wide-angle lens, 6 elements, 1.059 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.053  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0747, -0.015543, -0.00038971, 0.00019645),
    4: (0.0, 0.1298, 0.12424, -0.035824, -0.053659),
    5: (0.0, 0.065869, -0.047075, 0.05945, -0.034737),
    6: (0.0, 0.026302, 0.0016872, -0.051524, 0.015749),
    8: (0.0, -0.030981, -0.079893, 0.0096587, -0.23321),
    9: (0.0, 0.049512, -0.044215, 0.025688, -0.010969),
    10: (0.0, -0.19052, 0.029301, 0.0053296, 0.011495),
    11: (0.0, -0.21943, 0.071252, -0.022302, 0.0017949),
    12: (0.0, -0.0029702, -0.0089736, 0.0065314, -0.0012083),
    13: (0.0, 0.053038, 0.027086, -0.00079907, 0.00041798),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.619, 1.3, 1.589),  # 1
    (3.5, 2.103, None),
    (40.0, 0.75, 1.544),
    (1.295, 1.176, None),
    (57.933, 1.1, 1.64),  # 5
    (-4.573, 0.2, None),
    (0.0, 0.1, None),
    (7.129, 1.2, 1.544),
    (-1.217, 0.2, None),
    (-4.509, 0.6, 1.64),  # 10
    (1.657, 0.2, None),
    (2.472, 1.45, 1.544),
    (-1.754, 1.109, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.3, None),  # 15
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
