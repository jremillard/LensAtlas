"""Camera lens, 4 elements, 3.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.62145, -0.00040641, 0.00022739, -3.5578e-06, -7.2144e-07, 5.4253e-08),
    5: (-0.0020346, -0.00070998, -0.00013081, -7.8953e-06, -1.1741e-06, 1.4371e-07),
    6: (0.0041792, -0.00061737, -0.00015287, -1.9911e-05, 3.0156e-06, -1.6189e-07),
    7: (-2.3307, 0.0010641, -0.00017249, 1.1845e-05, 7.6619e-07, 1.7202e-08),
    9: (-8.0635, 0.00058566, 2.2153e-05, -2.7496e-05, 5.1637e-06, -2.8897e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.447, 1.17, 1.492),  # 1
    (3.314, 11.01, None),
    (0.0, 1.0, 1.492),
    (0.0, 3.6, None),
    (14.908, 1.5, 1.72916),  # 5
    (-11.452, 1.0, None),
    (9.066, 3.0, 1.492),
    (-3.2, 1.2, 1.583),
    (47.563, 1.0, None),
    (0.0, 2.8, 1.51633),  # 10
    (0.0, 3.72144, None),  # 11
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
