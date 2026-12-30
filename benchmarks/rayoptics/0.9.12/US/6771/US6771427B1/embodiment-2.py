"""Projector lens for steep projection with three aspheric plastic or glass lenses, 15.7 mm, F/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.967, -4.7621e-08, -1.1887e-13, -1.9196e-15, -1.6656e-19),
    4: (-3.427, -2.1521e-08, -4.356e-12, 2.4159e-15, -8.8558e-19),
    5: (-0.961, -3.921e-07, 6.203e-12, -2.0548e-15, -6.7797e-18),
    6: (38.098, -4.6976e-09, -1.2979e-12, -2.7614e-15, 3.356e-19),
    7: (-4.661, -1.9806e-07, 1.0092e-11, -5.3323e-16, 8.8135e-21),
    8: (-137.657, -3.2553e-08, 3.676e-13, -2.1936e-18, 5.1099e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 32.44, 1.51872),  # 1
    (0.0, 104.17, None),
    (114.85, 20.0, 1.59142),
    (-112.32, 237.0, None),
    (-97.19, 10.0, 1.51872),  # 5
    (-543.21, 300.0, None),
    (-170.55, 15.0, 1.51872),
    (127.52, 700.0, None),  # 8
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
out["f_first"] = focal_length(build(ROWS[0:6], first=1))
out["f"] = None  # this program cannot calculate it
out["angle_first_10"] = None  # this program cannot calculate it
out["angle_last_10"] = None  # this program cannot calculate it
out["angle_first_20"] = None  # this program cannot calculate it
out["angle_last_20"] = None  # this program cannot calculate it
out["angle_first_29p81"] = None  # this program cannot calculate it
out["angle_last_29p81"] = None  # this program cannot calculate it
print(json.dumps(out))
