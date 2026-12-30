"""Reflex viewfinder with relay lens and focusing aid on the second picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -5.5579e-05, 2.2107e-07, -4.2425e-09, 2.7962e-11),
    22: (0.0, -0.00015, 1.2e-06, 0.0, 0.0),
    35: (0.0, 5.6726e-05, -2.6809e-06, 3.4328e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (51.235, 4.7, 1.6968),  # 1
    (0.0, 1.0, None),
    (96.193, 1.8, 1.60311),
    (16.304, 4.4, None),
    (-164.796, 1.4, 1.51633),  # 5
    (14.132, 6.02, None),
    (19.023, 2.2, 1.84666),
    (27.718, 21.8759, None),
    (0.0, 14.825, None),
    (27.656, 4.48, 1.72916),  # 10
    (-20.537, 0.1, None),
    (-18.827, 0.9, 1.84666),
    (-168.916, 4.5129, None),
    (55.74, 4.0, 1.56014),
    (-20.391, 1.9405, None),  # 15
    (0.0, 4.04, 1.51633),
    (0.0, 4.67, 1.51633),
    (0.0, 6.5, None),
    (0.0, 6.6, None),
    (0.0, 1.7, None),  # 20
    (14.386, 4.0, 1.49241),
    (-41.772, 5.7, None),
    (0.0, 6.9, None),
    (6.058, 5.1, 1.6968),
    (-31.253, 0.91, None),  # 25
    (-4.451, 1.67, 1.5927),
    (7.853, 0.47, None),
    (17.731, 5.0, 1.6968),
    (-7.902, 6.72, None),
    (0.0, 6.98, None),  # 30
    (15.345, 8.3, 1.5254),
    (0.0, 6.65, 1.5254),
    (-30.082, 25.3, None),
    (27.718, 3.5, 1.49241),
    (-24.798, 15.0, None),  # 35
    (0.0, 0.0, None),  # 36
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
out["f_eyepiece"] = focal_length(build(ROWS[33:35], first=34))
out["first_image"] = None  # this program cannot calculate it
print(json.dumps(out))
