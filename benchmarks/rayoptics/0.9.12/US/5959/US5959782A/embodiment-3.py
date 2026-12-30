"""Wide-field microscope eyepiece with its imaging lens, 23.17 mm, 80 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 4.343e-06, 3.33e-10, 5.39e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (85.7692, 10.567, 1.51633),  # 1
    (-85.0851, 3.8913, 1.62004),
    (-1903.3425, 31.774, None),
    (0.0, 72.675, 1.56883),
    (0.0, 2.05, None),  # 5
    (0.0, 100.68, 1.56883),
    (0.0, 1.5, None),
    (164.2153, 5.4696, 1.80518),
    (-141.9611, 2.0, None),
    (-71.6276, 4.6492, 1.51633),  # 10
    (74.1632, 22.9127, None),
    (0.0, 11.9123, None),
    (-69.3973, 11.3834, 1.53996),
    (-31.636, 0.5, None),
    (132.5091, 16.2089, 1.60311),  # 15
    (-24.837, 4.0703, 1.76182),
    (-54.3046, 0.5, None),
    (27.3079, 10.0396, 1.7725),
    (101.1388, 17.5, None),
    (0.0, 0.0, None),  # 20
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
out["f_eyepiece"] = focal_length(build(ROWS[7:19], first=8))
out["f_rear"] = focal_length(build(ROWS[11:19], first=12))
print(json.dumps(out))
