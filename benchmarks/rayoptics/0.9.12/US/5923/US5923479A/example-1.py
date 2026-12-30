"""Wide-angle lens, 8 elements, 20.05163 mm, f/4.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-1.0, -1.4932e-10, -4.773e-13, 1.0914e-14, -4.0491e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (104.2263, 5.0, 1.48749),  # 1
    (-1132.0115, 3.0008, None),
    (81.8445, 3.0, 1.58913),
    (24.762, 8.7255, None),
    (1276.065, 3.0, 1.58913),  # 5
    (24.2932, 22.5948, None),
    (-645.0758, 10.0, 1.76182),
    (-58.0117, 11.6142, None),
    (0.0, 2.0098, None),
    (29.6045, 1.0, 1.58913),  # 10
    (21.362, 17.0338, None),
    (45.219, 13.3902, 1.48749),
    (-42.1492, 6.5373, None),
    (50.848, 2.0349, 1.76182),
    (25.0239, 2.4911, None),  # 15
    (34.2647, 5.8056, 1.48749),
    (-61.0751, 1.5603, None),
    (1536000.0, 0.0, 1001.0),
    (0.0, 2.0, 1.694),
    (0.0, 1.5075, None),  # 20
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, None),
    (0.0, 50.0, 1.58267),
    (0.0, 1.5018, None),  # 24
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
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:8], first=1))
out["fg2"] = focal_length(build(ROWS[9:24], first=10))
print(json.dumps(out))
