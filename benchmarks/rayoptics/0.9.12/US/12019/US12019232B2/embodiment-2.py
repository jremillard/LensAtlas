"""Endoscope objective, 2 elements, 0.586 mm, f/2.822. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.029  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (27.759809, -0.4360434, -483.5128, 12200.48, 327859.2, -10549690.0),
    2: (-2.351084, -3.402961, -41.21543, 627.0839, -5692.451, 23061.26),
    3: (45.06224, -1.409672, -56.34296, 127.878, 1645.103, -5311.689),
    4: (0.449844, -2.344056, -32.54907, 153.5844, -338.6175, 206.071),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.976923, 0.496712, 1.851),  # 1
    (-0.380989, 0.019344, None),
    (3.204712, 0.299125, 1.545),
    (0.646387, 0.15, None),
    (0.0, 0.21, 1.517),  # 5
    (0.0, 0.098817, None),  # 6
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
