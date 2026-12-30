"""Miniature camera lens, 3 elements, 3.88 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 0.057412443, 0.090357481, -0.16258233, 0.18935324, -0.070949038),
    2: (-25.70336, 0.11765694, 0.71733489, -8.6683466, 35.231229, -51.309397),
    3: (0.4515092, 0.018596367, -0.0070811228, 1.8135152, -3.0730054, 0.0),
    4: (-0.531608, -0.0044394887, -0.052206289, 0.13607374, -0.10480404, 0.014336758),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.254371, 1.0, 1.5435),  # 1
    (2.891737, 0.7, None),
    (-0.8398514, 0.6, 1.5854),
    (-1.422601, 0.1, None),
    (4.534197, 1.65, 1.816),  # 5
    (-67.19731, 1.107396, None),  # 6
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
