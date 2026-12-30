"""Relay lens of a rigid endoscope, 6 lenses, NA 0.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 5.98  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.49167e-05, 6.92624e-07, -2.78252e-08),
    9: (0.0, 4.49167e-05, -6.92624e-07, 2.78252e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.971, 27.02, 1.58913),  # 1
    (0.0, 0.5, None),
    (22.22, 6.02, 1.43875),
    (-9.172, 7.29, 1.834),
    (-16.838, 2.03, None),  # 5
    (0.0, 2.03, None),
    (16.838, 7.29, 1.834),
    (9.172, 6.02, 1.43875),
    (-22.22, 0.5, None),
    (0.0, 27.02, 1.58913),  # 10
    (-16.971, 5.98, None),  # 11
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
print(json.dumps(out))
