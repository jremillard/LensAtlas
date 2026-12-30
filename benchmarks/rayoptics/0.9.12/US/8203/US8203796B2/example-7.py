"""Miniature camera lens, 5 elements, 5.43 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.154, 0.0146019, 0.000867027, -0.001, 0.0),
    3: (-5.0, 0.0078382, 0.000224308, -0.000109538, 0.0),
    4: (3.593, -0.019396, 0.012512, 0.000566178, 0.0),
    5: (1.505, -0.0304522, 0.0115182, 0.000185302, 0.0),
    6: (1.351, -0.01, 0.0013, 0.0, 0.0),
    7: (-1.575, 0.0233107, -0.00569157, 0.0, 0.0),
    8: (-0.869, 0.0599547, -0.00695207, -0.000449331, 0.0),
    9: (-1.259, 0.01, 0.001, 0.0, 0.0),
    10: (-0.818, 0.0438227, -0.00400871, -2.87456e-05, 1.78791e-05),
    11: (15.0, -0.00866144, 0.00101133, -0.000184966, 5.56796e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (2.1, 0.85, 1.53071),
    (-10.0, 0.05, None),
    (9.391, 0.4, 1.63494),
    (2.428, 0.76, None),  # 5
    (-3.409, 0.66, 1.53071),
    (-1.539, 0.38, None),
    (-1.402, 0.83, 1.53071),
    (-1.3, 0.66, None),
    (-1.908, 0.5, 1.53071),  # 10
    (47.477, 0.6, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.45, None),  # 13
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
