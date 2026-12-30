"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2426, -0.04873, -0.4346, 1.915, -3.873, -10.18, 40.91, -23.76, -7.537, -54.19),
    4: (-596.4, -0.03266, -0.26, 0.8102, -1.361, -20.56, 57.47, 13.66, -30.19, -327.1),
    5: (20.1, -0.4344, 0.623, -7.056, 10.64, 10.72, -50.6, -30.4, -82.85, -239.5),
    8: (-100000000000.0, 0.0934, -0.1184, 0.03492, 0.00419, -0.007508, -0.0005305, 0.001281, 0.0002424, -0.0001494),
    9: (-15.79, 0.04223, -0.02043, -0.002452, 0.003037, 0.0008711, -0.0003629, 0.0, 0.0, 0.0),
    12: (-100000000.0, 0.2349, -0.3394, 0.161, -0.01859, -0.006069, 0.0007015, 0.0002949, 3.513e-05, -2.125e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.9554525843, 0.35, 1.48749),  # 1
    (0.0, 0.307632346, 1.48749),
    (0.0, 0.085, 1.58913),
    (15.28290012, 0.441, None),
    (-3.910270565, 0.080659231, 1.58913),  # 5
    (0.0, 1.0, 1.48749),
    (0.0, 0.21086471, 1.58913),
    (71.53238676, 0.164875216, None),
    (-1.898137458, 0.05, 1.58913),
    (0.0, 0.3, 1.693858),  # 10
    (0.0, 0.13, 1.58913),
    (-9.9155011, 0.059142514, None),  # 12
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
