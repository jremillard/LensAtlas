"""Camera lens, 4 elements, 5.57 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-3.28704, -0.0213513, 0.0140901, -0.00472643, 0.00090006, -7.3214e-05),
    5: (-0.0930905, 0.0180019, 0.00478605, -0.000337794, -4.73613e-05, 1.35961e-05),
    6: (-2.43176, -0.000729037, -0.000123875, -2.96179e-05, -3.06137e-09, 1.67186e-07),
    7: (-1.00536, -0.0262706, 0.00253339, -0.000205551, 6.19328e-06, -6.07915e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.245, 2.36, 1.48749),  # 1
    (-2.493, 0.56, 1.84666),
    (-3.799, 0.51, None),
    (-1.333, 1.19, 1.492),
    (-2.434, 0.1, None),  # 5
    (1.601, 1.01, 1.492),
    (1.739, 1.71, None),
    (0.0, 0.7, 1.51633),
    (0.0, 0.328969, None),  # 9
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
