"""Miniature camera lens, 4 elements, 5.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.6485, -0.0086696, -0.001753, -0.00047532, 0.0, 0.0),
    3: (0.5961, 0.001049, -0.00053218, 0.00014869, 0.0, 0.0),
    4: (-0.46944, 0.031433, -0.0024853, 0.0012762, 0.0, 0.0),
    6: (-2.3224, -0.018417, 0.0043578, -0.00057538, 5.1e-05, -2.0431e-06),
    7: (-1.62841, -0.019277, 0.0013051, -6.8297e-05, 4.8217e-06, -6.4744e-07),
    8: (-2.0, -0.021057, 0.0018409, -8.9877e-05, -6.5085e-07, 1.0551e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (7.962, 2.14, 1.5168),
    (-2.876, 1.003, None),
    (-1.615, 0.7, 1.5834),
    (-17.223, 1.65, 1.53048),  # 5
    (-2.271, 0.147, None),
    (2.592, 1.31, 1.53048),
    (1.985, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 1.190246, None),  # 10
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
