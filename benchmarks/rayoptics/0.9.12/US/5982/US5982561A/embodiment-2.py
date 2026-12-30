"""Relay viewfinder for a single-lens reflex camera, 6 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.908, -0.000219, 5.37e-06, 0.0),
    7: (0.123, 0.000173, 1.99e-06, -5.67e-10),
    9: (-1.727, 0.0, 0.0, 0.0),
    11: (-85.865, 3.91e-05, -6.06e-07, 1.21e-09),
    13: (-2.619, -1.12e-05, 2.29e-07, -5.53e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.1959, 2.8, 1.493),  # 1
    (-13.3333, 0.4, None),
    (-12.915, 1.0, 1.626),
    (11.4129, 1.6, None),
    (0.0, 5.4, None),  # 5
    (20.2211, 3.8, 1.527),
    (-9.898, 20.8438, None),
    (0.0, 16.1543, None),
    (25.0, 6.0, 1.527),
    (-28.5714, 6.80051, None),  # 10
    (48.662, 3.8, 1.716),
    (-26.3797, 2.84319, None),
    (-21.182, 1.0, 1.757),
    (-134.573, 15.0, None),  # 14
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
out["eyepiece"] = focal_length(build(ROWS[8:14], first=9))
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
