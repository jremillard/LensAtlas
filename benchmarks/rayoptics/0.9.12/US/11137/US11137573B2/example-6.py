"""Dot projector lens, 3 lenses, 3.61 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-9.5345, 0.001196, 0.24802, -0.22374, 0.56552, -0.99505),
    2: (-2.0031, -0.34922, 0.60953, -0.88702, 1.3545, -1.2899),
    3: (1.6115, -1.6735, 9.3122, -20.874, 25.616, 10.551),
    4: (-11.1385, 0.003597, 4.0683, -13.595, 30.584, -34.256),
    5: (-99.0, -0.08759, 0.044488, -0.01582, 0.016401, 0.005963),
    6: (-0.2983, -0.01427, -0.01, -0.00321, -0.00496, 0.000218),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1112, 0.5184, 1.74),  # 1
    (-1.9871, 0.4871, None),
    (-0.9304, 0.3, 1.55),
    (1.0504, 0.7562, None),
    (117.8825, 0.8875, 1.55),  # 5
    (-1.1177, 0.05, None),
    (0.0, 500.0, None),  # 7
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
