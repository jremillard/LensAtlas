"""Camera lens, 7 elements, 18.28 mm, f/2.51, field 76.6 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.91  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.88622e-06, -1.42073e-07, -3.19806e-09, 1.97408e-11),
    12: (-0.16558, 0.000159985, 1.84355e-06, -2.65881e-08, 1.97333e-10),
    14: (-0.21279, 1.80877e-05, 1.25436e-07, 5.41982e-10, 1.54602e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.77, 1.2, 1.497),  # 1
    (8.251, 5.94, None),
    (-20.537, 1.2, 1.48749),
    (-96.87, 0.13, None),
    (13.535, 3.62, 1.7725),  # 5
    (-62.66, 2.0, None),
    (0.0, 1.0, None),
    (21.118, 3.29, 1.788),
    (-9.881, 1.0, 1.69895),
    (18.982, 3.85, None),  # 10
    (-6.605, 1.22, 1.84666),
    (-14.621, 0.1, None),
    (-263.01, 5.44, 1.854),
    (-11.149, 12.838, None),
    (0.0, 3.2, 1.5168),  # 15
    (0.0, 0.5003863, None),  # 16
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
