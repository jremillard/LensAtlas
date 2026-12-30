"""Projection lens for a television tube, 104.3 mm, F/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.326, 1.04e-07, -1.25e-11, 3.98e-15, -3.54e-19),
    3: (0.01, -9.08e-08, -3.05e-11, 3.92e-15, -3.1e-18),
    6: (0.01, 2.23e-07, 9.48e-11, -4.75e-14, 8.94e-18),
    8: (0.0, 2.96e-07, 2.18e-10, -1.19e-13, 1.46e-17),
    9: (0.0, -3.54e-06, 2.81e-09, -1.67e-12, 4.07e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (319.058, 9.104, 1.491),  # 1
    (1175.302, 122.0, None),
    (63.931, 20.712, 1.491),
    (257.432, 0.2, None),
    (114.519, 12.406, 1.491),  # 5
    (-781.546, 27.255, None),
    (0.0, 5.0, 1.491),
    (-609.533, 29.426, None),
    (-49.37, 2.0, 1.491),
    (0.0, 5.558544, None),  # 10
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
