"""Binocular telescope with a lens that steadies the picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    5: (0.0, -2.5086e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (32.417, 4.8, 1.51633),  # 1
    (-103.351, 7.0, None),
    (-65.705, 1.8, 1.7352),
    (37.143, 3.0, None),
    (45.151, 4.0, 1.49176),  # 5
    (-84.074, 25.658, None),
    (0.0, 34.0, 1.56883),
    (0.0, 4.5, None),
    (0.0, 32.0, 1.56883),
    (0.0, 18.729, None),  # 10
    (64.332, 1.5, 1.80518),
    (13.062, 8.5, 1.60311),
    (-16.703, 0.5, None),
    (18.961, 4.5, 1.6968),
    (-110.195, 12.0, None),  # 15
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["f_objective"] = focal_length(build(ROWS[0:6], first=1))
out["fl_1"] = focal_length(build(ROWS[0:2], first=1))
out["fl_2"] = focal_length(build(ROWS[2:4], first=3))
out["fl_3"] = focal_length(build(ROWS[4:6], first=5))
print(json.dumps(out))
