"""Miniature camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.197, -0.0159, -0.00428, -0.0017, -0.00554),
    5: (6.623, 0.0589, -0.000267, 0.104, -0.0205),
    6: (-10.0, -0.0382, -0.0164, -0.00924, -0.00723),
    7: (3.191, 0.0114, -0.0344, 0.0163, -0.00301),
    8: (-0.776, -0.0234, -0.0609, 0.0548, -0.0119),
    9: (-10.0, -0.0536, -0.00461, 0.00397, -0.000539),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.336, 0.755, 1.51),  # 1
    (-6.356, 0.04, 1.6),
    (0.0, 0.5, 1.53),
    (0.0, 0.05, 1.6),
    (4.313, 0.576, None),  # 5
    (162.056, 1.08, 1.69),
    (-3.294, 0.408, None),
    (-1.46, 0.6, 1.59),
    (11.839, 0.3, None),  # 9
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
