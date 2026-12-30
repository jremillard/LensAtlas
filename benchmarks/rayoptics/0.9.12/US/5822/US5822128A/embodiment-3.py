"""Projection lens, 5 elements, 22.84 mm, f/4.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 9.0226e-06, -4.8807e-10, 5.2307e-12),
    2: (0.0, -1.278e-05, 7.3132e-09, -4.0791e-11),
    3: (0.0, 2.5293e-06, -6.0141e-09, -1.0841e-10),
    4: (0.0, 8.1843e-06, -4.1832e-10, 7.577e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (673.8857, 2.0, 1.49084),  # 1
    (16.8044, 62.5572, None),
    (-35.5898, 5.0, 1.49084),
    (-32.3543, 6.0, None),
    (87.1267, 17.0, 1.464501),  # 5
    (-39.4225, 10.0, None),
    (101.8354, 1.5, 1.805189),
    (30.1115, 17.0, 1.464501),
    (-58.7438, 58.4128, None),  # 9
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
