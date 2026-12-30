"""Projection lens for a flat computer display, 6 elements with a Fresnel lens, 255 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.5301059961, -2.595813e-07, 6.796243e-11, -1.416262e-14, 9.349121e-19),
    12: (-11773.469, 5.022582e-07, -3.281661e-11, 8.55752e-16, -7.441632e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (129.6071, 16.0, 1.696802),  # 1
    (-1345.7888, 0.12, None),
    (0.0, 17.95, None),
    (-125.8204, 8.0, 1.672701),
    (169.6892, 12.96, None),  # 5
    (-3091.1859, 18.0, 1.713),
    (-101.512, 0.1, None),
    (97.217, 14.0, 1.713),
    (90.6759, 82.5, None),
    (-96.2033, 8.0, 1.491),  # 10
    (-105.8315, 123.67, None),
    (332.2063, 7.0, 1.491),
    (0.0, 14.39314, None),  # 13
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
out["f_fresnel"] = focal_length(build(ROWS[11:13], first=12))
print(json.dumps(out))
