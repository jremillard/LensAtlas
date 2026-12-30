"""Objective lens for optical discs with a cemented color corrector, 3 mm, NA 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.5, 0.0, 0.0, 0.0, 0.0),
    4: (-0.58, 0.000754, -3.67e-05, 2.8e-05, -3.6e-05),
    5: (0.0, 0.0325, -0.01, 0.002, -0.000182),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.0, 1.74523),  # 1
    (-4.4, 1.0, 1.74404),
    (0.0, 5.0, None),
    (1.894, 2.2, 1.49282),
    (-4.186, 1.088, None),  # 5
    (0.0, 1.2, 1.57346),
    (0.0, 0.0, None),  # 7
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
out["f"] = focal_length(build(ROWS[0:5], first=1))
print(json.dumps(out))
