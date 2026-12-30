"""Camera lens, 7 elements, 3.83 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000456784, -4.69333e-05, 3.99426e-06, -1.16466e-07),
    6: (0.0, 0.000863548, -8.72028e-07, 1.72446e-06, 0.0),
    13: (0.0, 0.00288614, 4.93029e-06, -2.33918e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.093, 1.2, 1.492),  # 1
    (4.019, 2.5, None),
    (0.0, 1.7, 1.492),
    (0.0, 1.0, None),
    (-93.264, 2.0, 1.492),  # 5
    (-4.571, 2.0, None),
    (0.0, 2.0, None),
    (5.128, 2.4, 1.48749),
    (-9.832, 0.5, None),
    (-6.473, 1.2, 1.583),  # 10
    (4.609, 0.3, None),
    (5.971, 2.6, 1.492),
    (-4.211, 1.0, None),
    (0.0, 1.0, 1.51633),
    (0.0, 3.098559, None),  # 15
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
