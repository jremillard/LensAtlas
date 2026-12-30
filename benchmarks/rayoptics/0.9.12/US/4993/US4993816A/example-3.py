"""Projection television lens, 6 lenses, F/0.99, f = 82.433 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 980.77  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.105e-06, 6.642e-10, -2.522e-12, 8.587e-16),
    4: (0.0, 2.228e-07, 2.061e-10, -1.937e-12, 7.969e-16),
    11: (-1.0, 8.443e-07, -2.894e-09, 1.602e-12, -9.741e-16),
    12: (-0.5, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (86.07, 17.01, 1.639),  # 1
    (547.76, 2.31, None),
    (62.26, 8.24, 1.492),
    (106.7, 4.13, None),
    (302.46, 3.0, 1.728),  # 5
    (60.51, 12.64, None),
    (87.21, 19.03, 1.589),
    (-91.57, 11.65, None),
    (-134.1, 8.97, 1.517),
    (-67.43, 30.77, None),  # 10
    (-29.94, 3.2, 1.491),
    (-35.5, 5.0, 1.438),
    (0.0, 10.3, 1.542),
    (0.0, 0.0, None),  # 14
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
