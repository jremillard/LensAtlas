"""Endoscope objective, 7 elements, 3.849 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.6474, -0.00026149, 0.0008879, -1.2935e-05),
    2: (0.3418, 0.00051464, 2.3016e-05, -2.7431e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.6352, 0.7, 1.883),  # 1
    (1.8674, 3.9106, None),
    (-16.0896, 2.0, 1.697),
    (4.0931, 2.0, 1.6727),
    (-5.3191, 0.5, None),  # 5
    (0.0, 1.0, 1.51633),
    (0.0, 1.3, None),
    (-45.2022, 1.4, 1.53256),
    (-2.7134, 0.5, 1.84666),
    (-4.115, 0.1, None),  # 10
    (5.6043, 1.6, 1.72916),
    (-7.054, 0.5, 1.72825),
    (4.4921, 1.8, None),
    (0.0, 3.5, 1.54869),
    (0.0, 7.718, 1.695),  # 15
    (0.0, 0.002, None),
    (0.0, 1.082, 1.695),
    (0.0, -1.211088, None),  # 18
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
