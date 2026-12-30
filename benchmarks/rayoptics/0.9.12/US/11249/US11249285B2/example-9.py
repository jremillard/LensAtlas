"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.000308, -4.72e-06, -1.05e-06, 0.0),
    7: (0.0, 0.00202, -0.000106, 2.77e-06, 0.0),
    10: (0.91818, 0.00185, -0.00028, 8.43e-06, -1.15e-06),
    11: (3.2362, 0.00321, -4.49e-05, 9.68e-07, -9.45e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.102, 1.2, 1.51633),  # 1
    (4.408, 7.57, None),
    (-5.148, 3.5, 1.51633),
    (-6.461, 0.1, None),
    (0.0, 0.1, None),  # 5
    (5.552, 2.47, 1.6779),
    (-11.812, 0.24, None),
    (12.224, 0.86, 1.95906),
    (5.292, 1.06, None),
    (7.0, 3.5, 1.497),  # 10
    (7.993, 2.68, None),
    (0.0, 0.4, 1.51633),
    (0.0, 0.12, None),  # 13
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
