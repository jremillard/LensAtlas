"""Camera lens, 4 elements, 6.41 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-7.7682, -0.0018077, -0.0015109, 0.0, 0.0),
    9: (-5.5566, 0.0037295, -0.0018012, 9.7572e-05, 2.2157e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.3461, 3.5, 1.78472),  # 1
    (19.0636, 1.18, None),
    (10.3692, 0.79, 1.68893),
    (2.049, 2.36, None),
    (0.0, 0.5, None),  # 5
    (4.8468, 4.3, 1.58913),
    (-4.166, 0.24, None),
    (5.982, 1.4, 1.50848),
    (5.0184, 4.15, None),
    (0.0, 1.3, 1.5168),  # 10
    (0.0, -0.006779, None),  # 11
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
