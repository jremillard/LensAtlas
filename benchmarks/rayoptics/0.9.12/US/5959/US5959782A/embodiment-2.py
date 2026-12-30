"""Wide-field microscope eyepiece with its imaging lens, 22.906 mm, 80 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 4.8343e-06, 3.423e-10, 5.4239e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (114.0424, 10.2571, 1.51633),  # 1
    (-76.4366, 3.5262, 1.62004),
    (-272.3704, 31.4642, None),
    (0.0, 72.675, 1.56883),
    (0.0, 2.05, None),  # 5
    (0.0, 100.68, 1.56883),
    (0.0, 1.5, None),
    (164.2153, 5.339, 1.80518),
    (-85.4978, 4.5831, 1.51633),
    (39.37, 23.0312, None),  # 10
    (0.0, 11.9123, None),
    (-48.5353, 11.0187, 1.53996),
    (-28.3728, 0.5, None),
    (74.6549, 4.6647, 1.76182),
    (30.984, 16.8967, 1.60311),  # 15
    (-71.4032, 0.5, None),
    (29.0223, 10.0396, 1.7725),
    (101.1388, 17.5, None),
    (0.0, 0.0, None),  # 19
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
out["f_eyepiece"] = focal_length(build(ROWS[7:18], first=8))
out["f_rear"] = focal_length(build(ROWS[10:18], first=11))
print(json.dumps(out))
