"""Miniature camera lens, 2 elements, 1.93 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.097  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-27.9387, 0.025715, -0.093289, 0.00016142, 9.2758e-05),
    3: (-1.9142, -0.24149, -0.0040915, -4.3428e-05, -3.7265e-07),
    4: (-1.6239, 0.098149, 0.0016608, 1.8262e-05, 1.6129e-07),
    5: (-1.5803, 0.2149, 0.0088441, 0.0013388, 5.0377e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3446, None),  # 1
    (2.086, 1.4277, 1.531029),
    (-0.6, 0.3565, None),
    (-0.3489, 0.7996, 1.583599),
    (-0.6158, 0.0, None),  # 5
    (0.0, 0.55, 1.51678),
    (0.0, 0.2803, None),  # 7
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
