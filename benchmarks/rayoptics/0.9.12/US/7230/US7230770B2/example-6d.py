"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it
DISTANCE = 599.367  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 6.23856e-07, 3.81828e-10, 1.184364e-12, 1.094879e-16, -4.929732e-19, 2.753405e-22),
    2: (-1.0, 3.167735e-06, -2.052266e-09, -7.71805e-12, -5.983693e-15, 1.775379e-16, -2.343006e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (67.717, 6.0, 1.491738),  # 1
    (19.0387, 22.51327, None),
    (-121.8806, 2.5, 1.617998),
    (19.0748, 31.20149, None),
    (0.0, 25.0, None),  # 5
    (34.9195, 3.0, 1.74949),
    (-765.9801, 1.0, None),
    (0.0, 12.03295, None),
    (0.0, 4.84309, None),
    (0.0, 4.2, None),  # 10
    (-58.0139, 5.5, 1.496998),
    (-12.1448, 1.2, 1.834803),
    (73.8194, 0.7, None),
    (28.6152, 6.6, 1.516328),
    (-23.2712, 0.2, None),  # 15
    (1156.768, 1.2, 1.78798),
    (15.5959, 8.4, 1.496998),
    (-34.4229, 0.2, None),
    (23.5315, 6.0, 1.48749),
    (-71.5408, 6.0, None),  # 20
    (0.0, 23.0, 1.5168),
    (0.0, 5.5, None),
    (0.0, 3.0, 1.5094),
    (0.0, 0.48285, None),  # 24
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
