"""Projection lens, 6 elements, 22.921 mm, f/3.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 847.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.8151e-06, -9.3664e-10, 4.4765e-14),
    2: (0.0, -2.7993e-06, -9.4303e-10, 9.0258e-13),
    5: (0.0, -3.9629e-06, -4.6134e-08, 2.3064e-10),
    6: (0.0, 7.5819e-06, -1.077e-08, 1.594e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (96.6983, 7.0, 1.49108),  # 1
    (98.0, 3.0, None),
    (414.28, 2.0, 1.5168),
    (23.74, 65.0, None),
    (-32.9281, 5.0, 1.49108),  # 5
    (-30.0, 6.0, None),
    (509.69, 17.0, 1.61272),
    (-33.0, 10.0, None),
    (64.847, 1.5, 1.84666),
    (24.2, 14.5, 1.61272),  # 10
    (380.0, 41.3018, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["img"] = focus(lens)
print(json.dumps(out))
