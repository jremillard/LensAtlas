"""Rigid endoscope, objective and five relay lenses, field 86.4 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.018567, 9.377e-08, 1.4179e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2285, 1.51633),  # 1
    (0.0, 0.1524, None),
    (0.0, 0.1524, 1.788),
    (0.7016, 0.2285, None),
    (0.0, 0.7016, 1.788),  # 5
    (0.0, 3.1075, 1.788),
    (-1.8861, 0.0762, None),
    (-10.5334, 1.0742, 1.64),
    (-1.2951, 0.7847, 1.84666),
    (-2.0817, 0.7364, None),  # 10
    (3.9154, 0.4495, 1.72825),
    (1.2066, 0.7847, 1.7725),
    (2.1283, 3.0473, None),
    (8.6656, 18.2835, 1.62004),
    (0.0, 1.2875, None),  # 15
    (11.7746, 2.0188, 1.6516),
    (-2.6603, 1.0284, 1.8061),
    (-5.9421, 2.1407, None),
    (0.0, 18.2835, 1.62004),
    (-8.6656, 3.0473, None),  # 20
    (8.6656, 18.2835, 1.62004),
    (0.0, 1.2875, None),
    (11.7746, 2.0188, 1.6516),
    (-2.6603, 1.0284, 1.8061),
    (-5.9421, 2.1407, None),  # 25
    (0.0, 18.2835, 1.62004),
    (-8.6656, 3.0473, None),
    (8.6656, 18.2835, 1.62004),
    (0.0, 1.2875, None),
    (11.7746, 2.0188, 1.6516),  # 30
    (-2.6603, 1.0284, 1.8061),
    (-5.9421, 2.1407, None),
    (0.0, 18.2835, 1.62004),
    (-8.6656, 3.0473, None),
    (8.6656, 18.2835, 1.62004),  # 35
    (0.0, 1.2875, None),
    (11.7746, 2.0188, 1.6516),
    (-2.6603, 1.0284, 1.8061),
    (-5.9421, 2.1407, None),
    (0.0, 18.2835, 1.62004),  # 40
    (-8.6656, 3.0473, None),
    (8.6656, 18.2835, 1.62004),
    (0.0, 1.2875, None),
    (11.7746, 2.0188, 1.6516),
    (-2.6603, 1.0284, 1.8061),  # 45
    (-5.9421, 2.1407, None),
    (0.0, 16.5161, 1.62004),
    (0.0, 1.6531, 1.51633),
    (-19.2228, 1.584864, None),  # 49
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
