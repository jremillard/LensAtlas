"""Wide-angle lens, 2 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.270942, 0.065045, 0.985983, -0.62622, 2.738321),
    2: (9.329752, 0.01464, -17.6215, -8.8352, -877.896),
    3: (10.0096, -0.76205, 3.337396, -38.6229, -169.091),
    4: (0.510135, 0.271836, -1.15815, 3.819456, -2.71156),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.800353, 0.414264, 1.85135),  # 1
    (0.964198, 0.16, None),
    (-1.85625, 0.508718, 1.85135),
    (-0.73225, 0.170241, None),
    (0.0, 0.145, 1.5168),  # 5
    (0.0, 0.2, None),
    (0.0, 0.35, 1.5168),
    (0.0, 0.094382, None),  # 8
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
