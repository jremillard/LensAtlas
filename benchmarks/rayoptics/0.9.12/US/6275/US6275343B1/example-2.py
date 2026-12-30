"""Telecentric projector lens with prism, 16.7 mm F/3, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -4.913e-06, -1.3094e-08, 1.2628e-13),
    5: (0.0, -4.0869e-06, 6.6663e-09, -5.3678e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (192.628, 3.1, 1.5168),  # 1
    (25.931, 8.3, None),
    (39.152, 4.4, 1.493),
    (19.182, 47.0, None),
    (53.352, 3.0, 1.80358),  # 5
    (-210.082, 0.3, None),
    (0.0, 15.7, None),
    (-294.114, 2.2, 1.80518),
    (54.136, 4.5, 1.618),
    (-66.161, 2.5, None),  # 10
    (-182.469, 2.4, 1.6815),
    (33.904, 2.4, None),
    (37.908, 8.0, 1.4931),
    (-37.908, 0.3, None),
    (128.145, 2.8, 1.6815),  # 15
    (32.653, 4.9, None),
    (137.824, 5.6, 1.4931),
    (-57.246, 0.3, None),
    (43.413, 7.4, 1.4931),
    (-95.205, 10.0, None),  # 20
    (0.0, 34.0, 1.5168),
    (0.0, 0.4138803, None),  # 22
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
out["f_12"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))
