"""Viewfinder with an eyepiece that tilts, relay lens, 0.5 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00029678, -2.0454e-05, 1.7041e-06),
    5: (0.0, 1.3818e-06, -1.2111e-06, 2.2331e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.6259, 2.0, 1.49241),  # 1
    (-8.9357, 9.4936, None),
    (11.704, 4.3064, 1.49241),
    (-43.642, 46.0018, None),
    (-79.1357, 3.0129, 1.49241),  # 5
    (-59.7476, 1.0152, None),
    (38.8013, 4.1963, 1.7859),
    (-10.8582, 1.3597, 1.84666),
    (-35.6486, 63.6451, None),
    (-39.8188, 2.9995, 1.49241),  # 10
    (-14.4644, 10.7364, None),
    (16.436, 4.3186, 1.49241),
    (101.641, 19.4237, None),  # 13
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
out["front"] = focal_length(build(ROWS[4:9], first=5))
print(json.dumps(out))
