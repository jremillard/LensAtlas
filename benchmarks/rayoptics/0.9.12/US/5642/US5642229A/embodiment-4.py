"""Projection lens for a television tube, 140 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2842.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.367214, -7.709e-08, 1.83423e-11, -1.32171e-15, -9.20482e-20),
    2: (-1.518109, 2.89377e-08, 2.96698e-11, -2.03322e-15, 1.21392e-19),
    9: (25.199806, -8.85045e-07, 4.67624e-11, -4.70518e-15, 2.78671e-18),
    10: (10.616916, -9.67695e-07, 1.33904e-10, -1.48055e-14, 2.58483e-18),
    11: (-10.248675, -1.35128e-06, -3.40559e-10, 8.11296e-14, -2.85785e-17),
    12: (-0.178902, -1.17999e-06, -4.04064e-10, 9.37348e-14, -1.9972e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (134.257, 5.038, 1.492),  # 1
    (189.665, 25.374, None),
    (-309.769, 32.929, 1.5168),
    (-605.036, 11.951, None),
    (105.736, 27.0, 1.5891),  # 5
    (1384.415, 3.0, None),
    (406.721, 13.506, 1.5168),
    (-514.629, 20.0, None),
    (-340.815, 9.692, 1.492),
    (-236.8, 32.625, None),  # 10
    (203.886, 9.596, 1.492),
    (550.437, 18.729, None),
    (-68.54, 4.0, 1.5168),
    (-107.278, 8.061, None),
    (-95.0, 3.5, 1.62),  # 15
    (0.0, 15.0, 1.3997),
    (0.0, 7.0, 1.5374),  # 17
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
out["p1_over_p0"] = None  # this program cannot calculate it
print(json.dumps(out))
