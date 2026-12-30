"""Rigid endoscope, objective and five relay lenses, field 60 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 0.048214, 0.0048474, -0.01805),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2229, 1.51633),  # 1
    (0.0, 0.1486, None),
    (0.0, 0.1486, 1.788),
    (0.4928, 0.2229, None),
    (0.0, 0.6272, 1.788),  # 5
    (0.0, 1.8617, 1.788),
    (-1.8904, 0.2229, None),
    (3.6973, 1.4413, 1.64),
    (-1.0904, 0.3715, 1.84666),
    (-2.0668, 1.3967, None),  # 10
    (-1.2392, 0.3715, 1.72825),
    (0.0, 1.4785, 1.7725),
    (-1.8872, 2.9718, None),
    (8.451, 17.8306, 1.62004),
    (0.0, 1.2556, None),  # 15
    (11.4829, 1.9688, 1.6516),
    (-2.5944, 1.003, 1.8061),
    (-5.7949, 2.0877, None),
    (0.0, 17.8306, 1.62004),
    (-8.451, 2.9718, None),  # 20
    (8.451, 17.8306, 1.62004),
    (0.0, 1.2556, None),
    (11.4829, 1.9688, 1.6516),
    (-2.5944, 1.003, 1.8061),
    (-5.7949, 2.0877, None),  # 25
    (0.0, 17.8306, 1.62004),
    (-8.451, 2.9718, None),
    (8.451, 17.8306, 1.62004),
    (0.0, 1.2556, None),
    (11.4829, 1.9688, 1.6516),  # 30
    (-2.5944, 1.003, 1.8061),
    (-5.7949, 2.0877, None),
    (0.0, 17.8306, 1.62004),
    (-8.451, 2.9718, None),
    (8.451, 17.8306, 1.62004),  # 35
    (0.0, 1.2556, None),
    (11.4829, 1.9688, 1.6516),
    (-2.5944, 1.003, 1.8061),
    (-5.7949, 2.0877, None),
    (0.0, 17.8306, 1.62004),  # 40
    (-8.451, 2.9718, None),
    (8.451, 17.8306, 1.62004),
    (0.0, 1.2556, None),
    (11.4829, 1.9688, 1.6516),
    (-2.5944, 1.003, 1.8061),  # 45
    (-5.7949, 2.0877, None),
    (0.0, 16.107, 1.62004),
    (0.0, 1.6122, 1.51633),
    (-18.7467, 1.467855, None),  # 49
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
