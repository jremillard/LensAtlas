"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.5872, -0.015169, 0.0028143, -0.014063, 0.0),
    4: (0.0, 0.094079, 0.0040581, 0.012, 0.0),
    6: (0.0, 0.023924, -0.0038788, -0.00055994, 0.0),
    7: (-3.0771, 0.0061182, 0.015248, -0.0021155, 0.0),
    8: (-3.2033, -0.021148, -0.0028724, 0.0014865, -0.00013246),
    9: (-2.1411, -0.037778, 0.0046337, -0.00022796, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (3.6303, 1.0301, 1.52542),
    (-2.4866, 0.2596, None),
    (-1.5146, 0.6, 1.58423),
    (-68.8423, 0.2, None),  # 5
    (86.4611, 0.85, 1.52542),
    (-2.8323, 0.2, None),
    (1.8538, 0.8686, 1.52542),
    (1.5592, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.6417, None),  # 11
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
