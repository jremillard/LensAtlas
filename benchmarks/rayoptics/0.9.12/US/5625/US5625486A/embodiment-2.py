"""Viewfinder, 0.37 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.6537, -0.0021549, 0.00016141, -7.4217e-06, 2.0447e-07),
    2: (0.6794, 0.0014189, 0.00011025, -1.0161e-05, 3.6684e-07),
    4: (0.8088, -2.5206e-05, -1.4082e-06, 2.2519e-08, -2.8974e-10),
    5: (0.0, 7.1679e-05, 1.3972e-06, 2.8101e-08, 3.5384e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.6903, 11.64, 1.49241),  # 1
    (-6.1681, 2.85, None),
    (0.0, 16.4, None),
    (16.6575, 21.04, 1.49241),
    (-23.1695, 15.0, None),  # 5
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
out["front"] = focal_length(build(ROWS[0:2], first=1))
out["eyepiece"] = focal_length(build(ROWS[3:5], first=4))
out["angular_magnification"] = None  # this program cannot calculate it
print(json.dumps(out))
