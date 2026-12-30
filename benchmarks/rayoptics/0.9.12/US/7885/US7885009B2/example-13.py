"""Projection lens, 6 elements, 6.4 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0023296, -0.00011367, 2.262e-06, -3.1367e-08),
    2: (0.0, 0.0026351, -9.7837e-05, 1.6675e-06, -9.1805e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.558, 0.8, 1.8061),  # 1
    (4.023, 2.041, None),
    (-186.258, 5.306, 1.8467),
    (-13.106, 1.388, None),
    (0.0, 2.15, None),  # 5
    (0.0, 1.149, None),
    (-10.202, 2.425, 1.8052),
    (-7.483, 2.368, None),
    (-33.603, 0.6, 1.8467),
    (8.578, 3.42, 1.4875),  # 10
    (-10.343, 1.102, None),
    (16.016, 3.296, 1.6516),
    (-20.277, 2.544, None),
    (0.0, 13.6, 1.5163),
    (0.0, 0.001902902, None),  # 15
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
