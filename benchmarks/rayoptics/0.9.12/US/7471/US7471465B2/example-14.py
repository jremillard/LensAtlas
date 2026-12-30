"""Small fisheye lens, 5 elements, 0.8 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.04  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.831e-06, -1.233e-06, -1.587e-08, 3.807e-10),
    4: (0.4688, 0.002418, -3.278e-06, 7.911e-06, -7.313e-07),
    5: (0.0, -0.0007884, 2.45e-05, 2.063e-06, -9.015e-08),
    6: (-1.8539, 0.001912, 0.000556, -6.488e-05, 6.014e-06),
    7: (-0.1979, 0.0006338, -0.0002622, -9.766e-06, 0.0),
    8: (-11.7536, 0.02705, 0.03756, -0.01338, 0.0),
    9: (1.3483, -0.1118, -0.1379, 0.1929, 0.0),
    10: (-0.9363, 0.05198, 0.01666, -0.008647, 0.007173),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.474, 1.2, 1.6968),  # 1
    (9.066, 3.814, None),
    (34.716, 0.95, 1.5251),
    (6.328, 2.751, None),
    (-11.118, 0.85, 1.5251),  # 5
    (1.597, 0.8, None),
    (2.9, 7.0, 1.6073),
    (3.339, 0.1, None),
    (1.424, 2.95, 1.5251),
    (-1.575, 0.69, None),  # 10
    (0.0, 0.5, 1.5163),
    (0.0, 1.03, None),  # 12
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
