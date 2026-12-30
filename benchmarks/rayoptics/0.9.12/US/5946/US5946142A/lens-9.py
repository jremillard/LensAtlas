"""Projection television lens with liquid cooling, 90.33 mm F/1, lens 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.205306, -3.77711e-07, -6.80543e-10, 2.76889e-13, -2.92638e-17),
    2: (1.5, -9.3963e-07, 5.48052e-10, -1.69877e-13, 3.37537e-17),
    3: (8.0, 2.5007e-06, 4.3075e-10, -2.98735e-13, 5.40955e-17),
    4: (8.4, 1.94248e-06, -1.45666e-10, -7.76624e-15, 3.9663e-18),
    7: (0.0, -1.11617e-07, -2.69651e-11, -1.97791e-15, -1.56427e-17),
    8: (0.0, -5.02307e-07, 3.06274e-10, -1.28546e-13, -1.80677e-19),
    9: (-15.3, 2.76587e-08, 2.13667e-09, -1.35824e-12, 1.19636e-16),
    10: (0.0, 1.58758e-06, 2.05251e-09, -9.15005e-13, 5e-17),
    11: (0.0, -1.62935e-06, 1.40012e-09, -7.34993e-13, 2.07431e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (109.78, 8.874, 1.49334),  # 1
    (386.22, 16.778, None),
    (-562.36, 9.2, 1.49334),
    (-339.15, 10.013, None),
    (76.594, 22.3, 1.59137),  # 5
    (-235.0, 2.08, None),
    (-270.0, 4.0, 1.5889),
    (-450.0, 10.3, None),
    (18535.0, 8.4, 1.49334),
    (-400.0, 29.5, None),  # 10
    (-55.499, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (0.0, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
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
