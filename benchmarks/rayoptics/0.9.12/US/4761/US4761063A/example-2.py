"""Projection television lens, 5 lenses, F/1, f = 86.32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.006, -6.157e-07, 1.706e-10, -5.978e-14, -1.401e-17),
    2: (0.0, 6.057e-07, -3.946e-11, -6.124e-14, -6.421e-18),
    3: (0.0, -5.906e-08, -4.229e-10, 3.77e-14, 9.948e-18),
    4: (0.0, -1.031e-06, -3.683e-10, 1.53e-13, -1.536e-17),
    7: (0.0, -7.429e-09, -1.315e-09, 8.187e-13, -9.203e-16),
    8: (0.0, 5.11e-07, -1.012e-09, 2.921e-13, -5.759e-16),
    9: (-1.0, 3.271e-07, -2.862e-09, 2.012e-12, -8.8e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (110.675, 10.898, 1.492),  # 1
    (-665.404, 8.641, None),
    (159.921, 3.0, 1.596),
    (78.401, 22.63, None),
    (70.461, 21.899, 1.519),  # 5
    (-185.694, 21.774, None),
    (229.77, 8.158, 1.492),
    (-365.17, 37.0, None),
    (-31.735, 4.0, 1.491),
    (-48.0, 5.0, 1.438),  # 10
    (0.0, 10.3, 1.542),
    (0.0, 0.0, None),  # 12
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
