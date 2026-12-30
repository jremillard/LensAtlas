"""Composite camera lens with relay, 15 elements, -4.9737 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4
    18: (0.0, -7.242e-06),
    19: (0.0, 7.242e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (206.849, 3.07, 1.51633),  # 1
    (-206.849, 0.1, None),
    (112.397, 1.5, 1.8061),
    (17.827, 6.44, None),
    (435.054, 1.4, 1.6968),  # 5
    (36.456, 0.7, None),
    (25.758, 4.5, 1.80518),
    (116.421, 22.39, None),
    (0.0, 1.5, None),
    (58.125, 2.57, 1.70154),  # 10
    (-58.125, 1.46, None),
    (15.35, 2.79, 1.6968),
    (58.481, 0.55, None),
    (-123.305, 5.5, 1.80518),
    (14.523, 5.54, None),  # 15
    (256.227, 2.8, 1.713),
    (-23.537, 32.09, None),
    (32.451, 11.7, 1.51633),
    (-32.451, 65.8, None),
    (11.525, 1.65, 1.6968),  # 20
    (280.0, 0.1, None),
    (5.83, 2.03, 1.6968),
    (42.52, 0.8, None),
    (505.7, 1.05, 1.80518),
    (3.752, 1.0, None),  # 25
    (0.0, 0.92, None),
    (-4.624, 1.0, 1.5927),
    (336.653, 2.03, 1.883),
    (-7.871, 0.1, None),
    (14.372, 1.57, 1.804),  # 30
    (-33.385, 1.54, None),
    (0.0, 4.16, 1.51633),
    (0.0, 0.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 2.042053, None),  # 35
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
out["f_photo"] = focal_length(build(ROWS[0:17], first=1))
out["f_relay"] = focal_length(build(ROWS[19:31], first=20))
out["bf_photo"] = None  # this program cannot calculate it
out["m_relay"] = None  # this program cannot calculate it
out["bf_relay"] = None  # this program cannot calculate it
print(json.dumps(out))
