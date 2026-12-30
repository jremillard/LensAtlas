"""Endoscope objective, 6 elements, 1 mm, f/7.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.14395, -0.0062561),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2324, 1.769),  # 1
    (0.0, 0.1162, None),
    (2.7796, 0.5035, 1.78472),
    (0.4416, 0.2324, None),
    (0.0, 1.2018, 1.8061),  # 5
    (0.0, 1.8199, 1.8061),
    (-1.3028, 0.1743, None),
    (2.8753, 1.075, 1.60311),
    (-1.0855, 0.2324, 1.84666),
    (-3.0961, 0.2906, None),  # 10
    (-0.985, 0.3487, 1.84666),
    (-9.365, 0.1569, None),
    (2.7196, 0.6334, 1.6516),
    (-2.7196, 1.499492, None),  # 14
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
