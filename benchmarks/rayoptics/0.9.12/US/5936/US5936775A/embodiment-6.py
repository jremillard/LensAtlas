"""Viewfinder with real image. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.000747, -4.52e-06),
    4: (0.0, -7.5e-05, 1.013e-05),
    8: (0.0, -0.0002733, -4e-06),
    10: (0.0, -8.49e-05, 3.22e-07),
    13: (0.0, 8.49e-05, -3.22e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.652, 4.0, 1.49176),  # 1
    (-12.025, 6.2, None),
    (-18.483, 3.5, 1.49176),
    (-8.15, 35.4, None),
    (11.97, 3.5, 1.6968),  # 5
    (-11.97, 1.6, 1.78472),
    (70.16, 5.2, None),
    (8.0, 3.5, 1.49176),
    (15.898, 28.8, None),
    (-42.954, 3.5, 1.49176),  # 10
    (-10.866, 0.5, None),
    (10.866, 3.5, 1.49176),
    (42.954, 18.29, None),
    (0.0, 0.0, None),  # 14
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
out["f_II"] = focal_length(build(ROWS[4:9], first=5))
out["f_c"] = focal_length(build(ROWS[2:4], first=3))
print(json.dumps(out))
