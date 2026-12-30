"""Projection lens for a microparticle device, 5 elements, 19.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.99  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (-1.038328, 0.0, 0.0),
    3: (-0.6523937, 0.0, 0.0),
    10: (-5.70823, 6.02e-07, -2.59e-09),
    11: (-1.438124, 5.93e-08, -7.88e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6, None),  # 1
    (18.20013, 7.0, 1.72),
    (7.9759, 16.10581, None),
    (16.35992, 7.000469, 1.73),
    (-93.8475, 0.954016, None),  # 5
    (0.0, 11.78154, None),
    (-8.19784, 2.146288, 1.78),
    (59.29547, 5.736609, 1.68),
    (-17.3499, 0.1, None),
    (24.58653, 6.368737, 1.53),  # 10
    (-16.1125, 19.86221, None),  # 11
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
