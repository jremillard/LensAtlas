"""Telephoto lens, 7 elements, 15.6 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.622, 0.00105, 9.7e-05, -3.28e-07, 1e-06, -3.04e-08),
    5: (0.0, 0.00281, -1e-06, 3.82e-07, -2e-06, 1.19e-07),
    6: (0.0, -0.00566, 0.000769, -6.1e-05, 3e-06, -1.42e-08),
    7: (0.0, -0.0113, 0.000658, -0.000207, 5.7e-05, -3e-06),
    8: (0.0, -0.00852, 0.00148, -0.000189, -1.7e-05, 9e-06),
    9: (0.0, -0.0114, 0.00243, -0.000378, 5e-06, 5e-06),
    10: (0.0, -0.0111, -1.9e-05, 0.000737, -0.000193, 1.2e-05),
    11: (0.0, -0.0143, 0.00116, 0.000873, -0.000135, -8e-06),
    12: (0.0, -0.017, 0.00138, 0.000383, 1.2e-05, -3e-06),
    13: (0.0, -0.0142, 0.000724, 0.000482, -6.5e-05, 1.3e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.25, 1.5167),  # 1
    (0.0, 2.25, 1.5167),
    (0.0, 1.0, None),
    (3.8431725, 2.022982, 1.537),
    (-8.382301, 0.037431, None),  # 5
    (-27.19506, 0.967253, 1.621),
    (3.1050234, 0.784945, None),
    (4.7537732, 0.771871, 1.679),
    (-50.87882, 0.038269, None),
    (14.520609, 0.45, 1.621),  # 10
    (2.878257, 1.576073, None),
    (4.0295198, 0.535141, 1.547),
    (5.5923437, 1.657499, None),
    (0.0, 0.11, None),
    (0.0, 5.548538, None),  # 15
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
