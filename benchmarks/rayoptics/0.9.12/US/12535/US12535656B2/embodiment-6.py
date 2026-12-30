"""Infrared projection lens of three plastic lenses, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.0606, 0.24381, -44.288, 921.07, -11087.0, 67598.0, -189060.0, 187120.0),
    3: (-0.14113, 0.65441, -5.4653, 25.031, -54.529, 150.06, -1041.6, 2851.9),
    4: (-0.80249, 1.7799, -10.137, 104.54, -495.48, 1370.1, -2312.9, 2568.9),
    5: (-1.1312, 0.12642, -2.091, 10.891, -32.261, 44.222, -24.144, 3.2783),
    6: (-12.935, 0.25109, -0.31549, 0.051997, 0.25555, -0.19441, 0.044594, -0.0014533),
    7: (1.8657, -0.2581, 1.0357, -1.7543, 1.5195, -0.68059, 0.19464, -0.040306),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.111, None),  # 1
    (-1.471, 0.474, 1.6186),
    (-0.565, 0.293, None),
    (-0.28, 0.308, 1.6186),
    (-0.427, 0.032, None),  # 5
    (2.404, 1.063, 1.6186),
    (-2.597, 0.715, None),  # 7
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
