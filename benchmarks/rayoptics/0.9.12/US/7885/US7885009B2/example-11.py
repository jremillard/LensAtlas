"""Projection lens, 5 elements, 10.6 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00015954, 8.7617e-07, 9.2452e-09, -1.6296e-10),
    10: (0.0, 0.00026779, 6.7616e-07, 9.1987e-09, 4.5472e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.812, 0.8, 1.8467),  # 1
    (3.592, 3.213, None),
    (0.0, 0.5, None),
    (10.563, 1.412, 1.8467),
    (18.558, 2.056, None),  # 5
    (-3.774, 0.6, 1.8467),
    (16.949, 3.274, 1.8348),
    (-8.256, 1.033, None),
    (27.132, 4.32, 1.755),
    (-8.454, 1.097, None),  # 10
    (0.0, 11.5, 1.713),
    (0.0, 1.5, None),
    (0.0, 2.1, 1.5163),
    (0.0, -0.003929847, None),  # 14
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
