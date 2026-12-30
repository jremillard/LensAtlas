"""Camera lens, 6 elements, 4.67 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00021899, -7.1464e-06, 1.0891e-06, 0.0),
    12: (0.0, 0.0015933, -5.7616e-05, 7.7259e-06, -3.8745e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.551, 0.8, 1.48749),  # 1
    (6.14, 1.32, None),
    (147.959, 0.8, 1.48749),
    (7.145, 8.2, None),
    (0.0, 1.0, None),  # 5
    (32.774, 2.16, 1.6935),
    (-10.067, 2.63, None),
    (5.104, 2.95, 1.60311),
    (-31.004, 0.8, 1.80518),
    (4.151, 1.56, None),  # 10
    (11.35, 2.89, 1.58913),
    (-6.422, 1.25, None),
    (0.0, 0.83, 1.51633),
    (0.0, 1.33, 1.54771),
    (0.0, 0.5, None),  # 15
    (0.0, 0.62, 1.51633),
    (0.0, 1.03, None),  # 17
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
