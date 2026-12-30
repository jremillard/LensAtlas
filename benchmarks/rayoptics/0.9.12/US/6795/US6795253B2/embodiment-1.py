"""Camera lens, 4 elements, 1 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.035497, 0.1416509, -5.419014, 93.63338, -361.8564),
    2: (1.712492, 3.067998, 20.97959, 334.2231, 663.659),
    4: (-12.6695, -6.880247, 28.9412, 222.9366, 1034.822),
    5: (-0.224994, 1.270864, 23.36903, -282.1096, 1424.845),
    6: (-10.204, 9.671391, -9.04655, 28.77982, -28.48722),
    7: (-0.856, -4.705132, 14.30551, -31.21113, 25.29566),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.4963, 0.2369, 1.568653),  # 1
    (1.0069, 0.10531, None),
    (0.0, 0.17996, None),
    (-0.5958, 0.39086, 1.568653),
    (-0.379, 0.03277, None),  # 5
    (0.711, 0.26096, 1.508692),
    (0.4115, 0.22377, None),
    (0.0, 0.11189, 1.516329),
    (0.0, 0.0415679, None),  # 9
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
