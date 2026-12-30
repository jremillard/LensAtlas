"""Relay module for a rigid endoscope, each half of two cemented pairs with air between them, 1:1, F/7.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 0.6  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -3.395e-06, -2.392e-09, -1.628e-12),
    6: (0.0, 3.395e-06, 2.392e-09, 1.628e-12),
    8: (0.0, -3.395e-06, -2.392e-09, -1.628e-12),
    13: (0.0, 3.395e-06, 2.392e-09, 1.628e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (142.09, 6.0, 1.886),  # 1
    (-27.78, 2.874, 1.598),
    (50.246, 181.032, None),
    (-50.246, 2.874, 1.598),
    (27.78, 6.0, 1.886),  # 5
    (-142.09, 0.6, None),
    (0.0, 0.6, None),
    (142.09, 6.0, 1.886),
    (-27.78, 2.874, 1.598),
    (50.246, 181.032, None),  # 10
    (-50.246, 2.874, 1.598),
    (27.78, 6.0, 1.886),
    (-142.09, 0.6, None),  # 13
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
