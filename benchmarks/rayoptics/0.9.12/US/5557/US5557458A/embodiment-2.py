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
    1: (0.0, -0.00027506, 1.3332e-05, 4.6573e-08),
    7: (0.0, 4.7362e-06, 1.0638e-08, 5.2301e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.8865, 2.0, 1.49241),  # 1
    (-9.4502, 9.3926, None),
    (6.765, 4.2733, 1.49241),
    (20.4194, 53.9642, None),
    (38.8016, 3.9065, 1.7859),  # 5
    (-10.8577, 1.3109, 1.84666),
    (-36.4315, 64.6192, None),
    (-27.5324, 3.0205, 1.49241),
    (-14.8418, 10.9056, None),
    (14.8752, 1.6234, 1.60311),  # 10
    (74.1481, 17.9529, None),  # 11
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
out["front"] = focal_length(build(ROWS[4:7], first=5))
print(json.dumps(out))
