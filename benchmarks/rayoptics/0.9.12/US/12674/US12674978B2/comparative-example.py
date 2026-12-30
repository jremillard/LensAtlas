"""Headset eyepiece, 2 elements, 15.908 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.83587e-06, -5.07475e-09, -1.36718e-10, 0.0),
    3: (0.0, 1.18732e-05, -1.1717e-08, 0.0, 0.0),
    5: (-0.955407, 9.08921e-08, 5.01351e-09, -2.17939e-11, 2.09274e-14),
    7: (0.0, 1.18732e-05, -1.1717e-08, 0.0, 0.0),
    9: (-0.955407, 9.08921e-08, 5.01351e-09, -2.17939e-11, 2.09274e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 12.0, None),  # 1
    (414.2717, 2.635, 1.6355),
    (-111.1267, 1.912, None),
    (0.0, 6.5, 1.5439),
    (-46.6652, -6.5, "mirror"),  # 5
    (0.0, -1.912, None),
    (-111.1267, 1.912, "mirror"),
    (0.0, 6.5, 1.5439),
    (-46.6652, 1.545, None),
    (0.0, 0.281, 1.4917),  # 10
    (0.0, 0.7, 1.5168),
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
