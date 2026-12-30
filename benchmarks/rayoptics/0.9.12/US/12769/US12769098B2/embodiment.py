"""Small wide projection lens with prism, 3.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.815, 2.08e-06, -5e-10, 2.04e-13),
    2: (-0.765, 3.24e-06, 1.03e-06, 2.05e-09),
    13: (-8.07, -6.01e-05, 5.43e-06, -1.06e-08),
    14: (-3.52, -1.45e-05, 5.02e-08, -1.88e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.35, 1.53, 1.531),  # 1
    (5.236, 6.21, None),
    (-90.89, 1.2, 1.497),
    (6.522, 6.0, None),
    (12.22, 3.39, 1.74),  # 5
    (-233.8, 3.56, None),
    (0.0, 3.22, None),
    (62.2, 3.66, 1.52),
    (-4.98, 0.991, 1.86),
    (-17.89, 0.1856, None),  # 10
    (-58.77, 2.89, 1.52),
    (-8.89, 0.198, None),
    (17.0, 2.569, 1.5),
    (-14.157, 1.698, None),
    (0.0, 10.0, 1.622),  # 15
    (0.0, 0.5, None),
    (0.0, 0.7, 1.51),
    (0.0, 0.6193, None),  # 18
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
out["f_front"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))
