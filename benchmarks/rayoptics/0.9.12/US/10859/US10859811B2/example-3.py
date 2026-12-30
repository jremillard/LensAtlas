"""Relay lens of a rigid endoscope, 8 lenses, NA 0.126. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.4989  # of the object

ASPHERES = {  # surface: K, A4
    4: (1.3352, -0.0078861),
    10: (1.3352, 0.0078861),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.5468, 3.9128, 2.01169),  # 1
    (-3.4156, 0.6815, 1.62409),
    (1.7079, 0.5501, None),
    (2.6173, 4.0384, 1.43985),
    (-1.6017, 0.5039, 1.51825),  # 5
    (-2.9709, 0.1004, None),
    (0.0, 0.1004, None),
    (2.9709, 0.5039, 1.51825),
    (1.6017, 4.0384, 1.43985),
    (-2.6173, 0.5501, None),  # 10
    (-1.7079, 0.6815, 1.62409),
    (3.4156, 3.9128, 2.01169),
    (-5.5468, 1.4989, None),  # 13
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
out["TL"] = None  # this program cannot calculate it
print(json.dumps(out))
