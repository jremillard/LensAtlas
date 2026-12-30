"""Telescope with a rear converter, 1.30 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.1, -0.001086, 7.2865e-05, -1.3566e-06),
    9: (0.0, -0.0039279, 0.00013837, -1.7565e-06),
    10: (-0.895, -0.0002967, -9.1e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (46.478, 4.6, 1.51633),  # 1
    (-34.85, 1.5, 1.62004),
    (-139.15, 24.0, None),
    (0.0, 30.0, 1.56883),
    (0.0, 1.5, None),  # 5
    (0.0, 30.0, 1.56883),
    (0.0, 8.86, None),
    (-8.277, 4.5, 1.49176),
    (-100.0, 6.76, None),
    (57.904, 1.6, 1.58547),  # 10
    (8.96, 7.15, 1.49176),
    (-13.73, 0.3, None),
    (17.093, 5.12, 1.48749),
    (-17.903, 10.0, None),  # 14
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
out["f_objective"] = focal_length(build(ROWS[0:3], first=1))
out["f_objective_converter"] = focal_length(build(ROWS[0:9], first=1))
print(json.dumps(out))
