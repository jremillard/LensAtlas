"""Endoscope objective, 4 elements, 1 mm, f/2.511. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 0.075385, -0.10527, 0.062616),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3375, 1.883),  # 1
    (0.9209, 0.7167, None),
    (2.2429, 1.4831, 1.72),
    (-1.9662, 0.088, None),
    (0.0, 0.3552, 1.52287),  # 5
    (0.0, 0.0266, None),
    (0.0, 0.5506, 1.52),
    (0.0, 0.0877, None),
    (2.3798, 0.8765, 1.6968),
    (-1.033, 0.194, 1.84666),  # 10
    (-3.1602, 0.0888, None),
    (0.0, 0.3552, 1.52287),
    (0.0, 0.4498, None),
    (0.0, 0.8881, 1.51633),
    (0.0, -0.08640538, None),  # 15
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
