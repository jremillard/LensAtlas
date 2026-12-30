"""Wide-field microscope eyepiece with its imaging lens, 23.323 mm, 80 degrees. RayOptics 0.9.12.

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
    13: (0.0, 5.1367e-06, -2.8994e-09, 3.5052e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (114.134, 10.2575, 1.51633),  # 1
    (-76.513, 3.5274, 1.62004),
    (-267.367, 23.3723, None),
    (0.0, 76.57, 1.56883),
    (0.0, 1.0, None),  # 5
    (0.0, 110.748, 1.56883),
    (0.0, 1.5, None),
    (184.821, 5.3397, 1.80518),
    (-79.457, 4.5842, 1.51633),
    (39.37, 23.0322, None),  # 10
    (0.0, 11.9133, None),
    (-81.9257, 11.4015, 1.49241),
    (-29.4032, 0.5, None),
    (81.9249, 16.8972, 1.60311),
    (-32.5702, 4.6652, 1.76182),  # 15
    (-65.098, 0.5, None),
    (31.5835, 10.04, 1.7725),
    (101.004, 17.5, None),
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
