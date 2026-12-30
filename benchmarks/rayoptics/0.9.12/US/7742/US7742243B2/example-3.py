"""Projection lens, eight elements, two groups. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.9896, 1.42e-05, -8.47e-08, 3.87e-10, 7.12e-13),
    2: (-0.8105889, 2.33e-05, -5.69e-09, -1.99e-09, 2.06e-11),
    14: (-748.1059, 2.68e-05, -1.04e-07, 1.76e-09, -4.39e-12),
    15: (-0.4196788, 1.26e-05, 9.62e-08, -1.61e-10, 3.23e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (58.051, 2.41, 1.5247),  # 1
    (11.667, 2.202, None),
    (21.439, 3.004, 1.806),
    (103.82, 2.701, None),
    (-21.595, 1.501, 1.6175),  # 5
    (20.408, 2.524, None),
    (30.179, 3.302, 1.6742),
    (-51.502, 6.5, None),
    (41.495, 2.383, 1.6987),
    (-40.266, 0.918, None),  # 10
    (0.0, 11.36, None),
    (-19.698, 1.5, 1.8467),
    (73.743, 1.214, None),
    (153.785, 10.0, 1.5247),
    (-20.171, 0.2, None),  # 15
    (47.879, 7.871, 1.6178),
    (-34.109, 2.0, None),
    (0.0, 22.0, 1.6477),
    (0.0, 1.0, None),
    (0.0, 0.7, 1.5184),  # 20
    (0.0, 1.0, None),
    (0.0, 0.7, 1.523),
    (0.0, 8.012, None),  # 23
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
out["f1"] = focal_length(build(ROWS[0:8], first=1))
out["f2"] = focal_length(build(ROWS[8:17], first=9))
print(json.dumps(out))
