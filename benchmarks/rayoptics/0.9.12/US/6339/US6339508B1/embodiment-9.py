"""Camera lens, 6 elements, 4.53 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.0020496, -8.3731e-05, 1.3273e-05, -5.1232e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.243, 0.8, 1.48749),  # 1
    (5.737, 1.53, None),
    (80.379, 0.8, 1.48749),
    (7.142, 9.2, None),
    (0.0, 1.0, None),  # 5
    (-76.066, 1.5, 1.801),
    (-9.737, 1.6, None),
    (5.35, 3.32, 1.60311),
    (-6.961, 0.8, 1.80518),
    (7.255, 3.48, None),  # 10
    (11.0, 2.07, 1.58913),
    (-10.135, 0.48, None),
    (0.0, 0.8, 1.51633),
    (0.0, 1.61, 1.54771),
    (0.0, 0.8, None),  # 15
    (0.0, 0.75, 1.51633),
    (0.0, 1.19, None),  # 17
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
