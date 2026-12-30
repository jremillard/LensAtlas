"""Infrared projection lens, 3 elements, 3.97 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.56401, -0.016428, 0.81745, -1.3449, -4.9451, 26.908, -44.007, 25.13),
    4: (-43.578, -0.26361, -2.9659, -0.58955, 35.679, 3.2559, -688.03, 1746.7),
    5: (-6.5526, -2.272, -5.64, 2.742, 130.62, 128.16, -3315.7, 8179.5),
    6: (-0.3082, -5.6866, 13.68, -344.58, 3367.2, -5321.7, -143230.0, 661020.0),
    7: (19.174, -0.61405, 3.1173, -56.228, 440.04, -1946.6, 4455.1, -3923.1),
    8: (-0.30185, -0.41953, 1.2036, -8.6245, 23.537, -17.879, -54.213, 90.815),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.293, None),  # 1
    (0.0, -0.293, None),
    (0.926, 1.069, 1.62),
    (1.251, 0.051, None),
    (0.71, 0.352, 1.62),  # 5
    (0.328, 0.92, None),
    (-3.183, 0.499, 1.62),
    (-0.846, 0.497, None),  # 8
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
