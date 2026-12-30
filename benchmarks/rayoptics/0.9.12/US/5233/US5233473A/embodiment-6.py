"""Rigid endoscope, objective and five relay lenses, field 86.4 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.049  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.025247, -5.7857e-09, 2.6734e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2426, 1.51633),  # 1
    (0.0, 0.1617, None),
    (0.0, 0.1617, 1.788),
    (0.8059, 0.2426, None),
    (0.0, 0.6783, 1.788),  # 5
    (0.0, 3.3652, 1.788),
    (-2.262, 0.0809, None),
    (11.5345, 1.1403, 1.64),
    (-1.3748, 0.833, 1.84666),
    (-2.448, 0.1662, None),  # 10
    (3.3994, 0.4771, 1.72825),
    (1.5146, 0.833, 1.7725),
    (2.0195, 3.2348, None),
    (9.199, 19.4089, 1.62004),
    (0.0, 1.3667, None),  # 15
    (12.4993, 2.1431, 1.6516),
    (-2.824, 1.0918, 1.8061),
    (-6.3079, 2.2725, None),
    (0.0, 19.4089, 1.62004),
    (-9.199, 3.2348, None),  # 20
    (9.199, 19.4089, 1.62004),
    (0.0, 1.3667, None),
    (12.4993, 2.1431, 1.6516),
    (-2.824, 1.0918, 1.8061),
    (-6.3079, 2.2725, None),  # 25
    (0.0, 19.4089, 1.62004),
    (-9.199, 3.2348, None),
    (9.199, 19.4089, 1.62004),
    (0.0, 1.3667, None),
    (12.4993, 2.1431, 1.6516),  # 30
    (-2.824, 1.0918, 1.8061),
    (-6.3079, 2.2725, None),
    (0.0, 19.4089, 1.62004),
    (-9.199, 3.2348, None),
    (9.199, 19.4089, 1.62004),  # 35
    (0.0, 1.3667, None),
    (12.4993, 2.1431, 1.6516),
    (-2.824, 1.0918, 1.8061),
    (-6.3079, 2.2725, None),
    (0.0, 19.4089, 1.62004),  # 40
    (-9.199, 3.2348, None),
    (9.199, 19.4089, 1.62004),
    (0.0, 1.3667, None),
    (12.4993, 2.1431, 1.6516),
    (-2.824, 1.0918, 1.8061),  # 45
    (-6.3079, 2.2725, None),
    (0.0, 17.5327, 1.62004),
    (0.0, 1.7548, 1.51633),
    (-20.406, 1.689845, None),  # 49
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["image_height"] = None  # this program cannot calculate it
out["distortion"] = None  # this program cannot calculate it
print(json.dumps(out))
