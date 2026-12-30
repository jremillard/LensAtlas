"""Viewfinder with real image. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.001094, 0.0),
    2: (0.0, -0.0002892, 0.0),
    6: (0.0, -0.0001092, 3.45e-07),
    9: (0.0, 0.0001092, -3.45e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.127, 6.0, 1.49176),  # 1
    (-8.559, 45.48, None),
    (25.248, 4.0, 1.7),
    (-7.011, 1.6, 1.80518),
    (-19.34, 49.62, None),  # 5
    (-24.413, 3.5, 1.49176),
    (-10.233, 0.5, None),
    (10.233, 3.5, 1.49176),
    (24.413, 19.84, None),
    (0.0, 0.0, None),  # 10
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
out["f_II"] = focal_length(build(ROWS[2:5], first=3))
print(json.dumps(out))
