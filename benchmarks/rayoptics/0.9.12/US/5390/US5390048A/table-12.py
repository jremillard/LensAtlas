"""Projection lens, 10 elements, 56.408 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-40.2603, -7.81059e-07, 1.52193e-09, -7.58747e-13, 2.44728e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (145.383, 9.0, 1.51825),  # 1
    (1845.534, 0.2, None),
    (93.695, 3.0, 1.59143),
    (47.121, 14.7, None),
    (113.826, 3.0, 1.6966),  # 5
    (47.82, 39.69, None),
    (-54.018, 2.0, 1.6966),
    (37.545, 9.0, 1.62408),
    (-56.483, 79.95, None),
    (-132.019, 2.0, 1.79192),  # 10
    (241.207, 8.5, 1.51825),
    (-71.42, 0.3, None),
    (-311.482, 6.7, 1.51825),
    (-114.074, 0.2, None),
    (176.276, 8.5, 1.51825),  # 15
    (-137.44, 165.0, None),
    (0.0, 8.0, 1.49383),
    (-96.369, 8.462449, None),  # 18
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
