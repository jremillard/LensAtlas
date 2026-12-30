"""Rigid endoscope, objective and five relay lenses, field 60 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.031317, -2.764e-07, -2.7204e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2049, 1.51633),  # 1
    (0.0, 0.1366, None),
    (0.0, 0.1366, 1.788),
    (0.8904, 0.2049, None),
    (0.0, 0.5308, 1.788),  # 5
    (0.0, 2.884, 1.788),
    (-2.2026, 0.2049, None),
    (-12.5008, 1.3249, 1.64),
    (-1.161, 0.3415, 1.84666),
    (-1.9261, 0.9644, None),  # 10
    (5.0616, 0.3415, 1.72825),
    (13.1778, 1.3591, 1.7725),
    (4.1719, 2.7319, None),
    (7.7687, 16.3911, 1.62004),
    (0.0, 1.1542, None),  # 15
    (10.5559, 1.8099, 1.6516),
    (-2.3849, 0.922, 1.8061),
    (-5.3271, 1.9191, None),
    (0.0, 16.3911, 1.62004),
    (-7.7687, 2.7319, None),  # 20
    (7.7687, 16.3911, 1.62004),
    (0.0, 1.1542, None),
    (10.5559, 1.8099, 1.6516),
    (-2.3849, 0.922, 1.8061),
    (-5.3271, 1.9191, None),  # 25
    (0.0, 16.3911, 1.62004),
    (-7.7687, 2.7319, None),
    (7.7687, 16.3911, 1.62004),
    (0.0, 1.1542, None),
    (10.5559, 1.8099, 1.6516),  # 30
    (-2.3849, 0.922, 1.8061),
    (-5.3271, 1.9191, None),
    (0.0, 16.3911, 1.62004),
    (-7.7687, 2.7319, None),
    (7.7687, 16.3911, 1.62004),  # 35
    (0.0, 1.1542, None),
    (10.5559, 1.8099, 1.6516),
    (-2.3849, 0.922, 1.8061),
    (-5.3271, 1.9191, None),
    (0.0, 16.3911, 1.62004),  # 40
    (-7.7687, 2.7319, None),
    (7.7687, 16.3911, 1.62004),
    (0.0, 1.1542, None),
    (10.5559, 1.8099, 1.6516),
    (-2.3849, 0.922, 1.8061),  # 45
    (-5.3271, 1.9191, None),
    (0.0, 14.8066, 1.62004),
    (0.0, 1.482, 1.51633),
    (-17.2332, 1.359331, None),  # 49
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
