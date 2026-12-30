"""Projection lens, 10 elements, 60.293 mm, f/4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-66.6516, -8.2194e-07, 2.79799e-10, -1.94168e-13, 1.16597e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (99.398, 3.0, 1.51825),  # 1
    (52.135, 15.0, None),
    (168.868, 10.0, 1.65222),
    (-204.627, 0.85, None),
    (116.583, 3.0, 1.68081),  # 5
    (34.618, 55.0, None),
    (-1192.442, 4.0, 1.65222),
    (-36.333, 2.0, 1.68081),
    (500.097, 52.09, None),
    (-214.689, 2.0, 1.81265),  # 10
    (133.307, 7.6, 1.51825),
    (-105.752, 1.7, None),
    (-1927.078, 5.4, 1.51825),
    (-92.932, 0.2, None),
    (277.825, 8.0, 1.51825),  # 15
    (-105.824, 165.0, None),
    (0.0, 7.0, 1.49383),
    (-108.49, 8.443204, None),  # 18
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
