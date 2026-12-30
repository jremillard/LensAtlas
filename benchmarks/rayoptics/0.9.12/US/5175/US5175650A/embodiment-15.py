"""Endoscope objective, 4 elements, 1 mm, f/4.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.039178, -0.0057259),
    9: (0.0, -0.025386, 0.0042102),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (60.9504, 0.7005, 1.883),  # 1
    (0.964, 0.8875, None),
    (0.0, 0.8929, 1.52287),
    (0.0, 0.2273, None),
    (19.0928, 1.3545, 1.72916),  # 5
    (-2.4303, 0.0962, None),
    (0.0, 1.3736, 1.52),
    (0.0, 0.3336, None),
    (2.8398, 1.5085, 1.60311),
    (-1.6896, 0.4377, 1.84666),  # 10
    (-3.2673, 0.7074, None),
    (0.0, 2.2115, 1.51633),
    (0.0, -0.043412, None),  # 13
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
