"""Telecentric projector lens with prism, 17 mm F/3, example 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, 1.5993e-06, -7.5948e-09, -7.4659e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.995, 4.4, 1.48749),  # 1
    (26.161, 12.0, None),
    (74.584, 5.6, 1.4927),
    (18.899, 48.4, None),
    (22.837, 2.0, 1.80518),  # 5
    (20.03, 3.5, None),
    (61.131, 3.9, 1.7569),
    (-113.879, 1.9, None),
    (0.0, 21.1, None),
    (-269.249, 4.0, 1.497),  # 10
    (-37.244, 0.3, None),
    (-107.207, 2.4, 1.6815),
    (36.912, 2.0, None),
    (34.173, 7.8, 1.497),
    (-47.562, 0.3, None),  # 15
    (-265.161, 2.8, 1.6815),
    (31.457, 3.8, None),
    (52.182, 7.0, 1.4931),
    (-51.292, 0.3, None),
    (35.751, 7.0, 1.4931),  # 20
    (-7249.529, 6.0, None),
    (0.0, 32.5, 1.5168),
    (0.0, 6.82098, None),  # 23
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_12"] = focal_length(build(ROWS[0:8], first=1))
print(json.dumps(out))
