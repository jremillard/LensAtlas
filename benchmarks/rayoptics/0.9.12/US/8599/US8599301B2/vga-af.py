"""Camera lens with a liquid-like focusing layer, 1.5 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.08  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.04, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.0, 0.2153, -0.4558, 0.5998, 0.01651),
    5: (0.0, 0.0, -1.302, 0.3804, 0.271, -3.341),
    6: (0.0, 0.3325, -2.274, -5.859, 25.5, -50.31),
    7: (0.0, 0.7246, -0.5474, -1.793, 0.6142, -70.88),
    8: (0.0, 0.0, 1.017, 9.634, -62.33, 81.79),
    9: (0.0, 0.0, -11.69, 56.16, -115.0, 85.75),
    10: (0.0, 0.6961, -2.4, 0.5905, 6.77, -7.627),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.06, 1.43),  # 1
    (0.0, 0.2, 1.526),
    (0.0, 0.05, None),
    (0.8414661, 0.3366751, 1.37),
    (0.7257141, 0.4340219, 1.62),  # 5
    (0.6002909, 0.2037323, 1.37),
    (1.128762, 0.3617095, 1.62),
    (1.872443, 0.65, 1.37),
    (-6.776813, 0.03803262, 1.62),
    (2.223674, 0.2159973, 1.37),  # 10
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
