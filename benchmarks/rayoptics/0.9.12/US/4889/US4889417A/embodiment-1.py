"""Projection lens, 4 elements, 171.43 mm, f/1.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.0934e-08, 5.9278e-12, -7.0601e-16, 2.1278e-20),
    6: (88.047, 5.9616e-08, -1.0784e-12, 3.9477e-16, 1.576e-21),
    7: (-0.71157, -3.4235e-08, -3.0137e-12, 3.7508e-16, 3.6291e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 4.0, 1.49305),  # 1
    (0.0, 162.0, None),
    (185.9, 30.0, 1.51841),
    (-370.358, 0.5, None),
    (520.0, 10.5, 1.49305),  # 5
    (-908.15, 177.0, None),
    (-77.72, 4.0, 1.5871),
    (-91.5, 5.83, 1.4058),
    (0.0, 10.0, 1.54),
    (0.0, 0.05520238, None),  # 10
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
