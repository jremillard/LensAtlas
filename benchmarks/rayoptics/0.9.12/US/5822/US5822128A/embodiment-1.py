"""Projection lens, 5 elements, 22.921 mm, f/3.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.1812e-06, -9.3547e-11, 2.9535e-12),
    2: (0.0, -7.0183e-06, -7.7641e-09, 2.8964e-12),
    3: (0.0, -7.2215e-07, -6.4168e-09, 1.9658e-10),
    4: (0.0, 8.9861e-06, 4.6568e-08, 1.4711e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (243.6674, 2.0, 1.49084),  # 1
    (20.1085, 65.0, None),
    (-33.0, 5.0, 1.49084),
    (-30.0, 6.0, None),
    (124.6687, 17.0, 1.5168),  # 5
    (-33.7344, 10.0, None),
    (104.4933, 1.5, 1.805189),
    (26.9614, 17.0, 1.5168),
    (-87.7359, 46.3758, None),  # 9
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
