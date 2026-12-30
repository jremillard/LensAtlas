"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.77738, 0.00067421, 1.392e-06, 8.2409e-07, -3.4151e-07),
    7: (0.0, 0.0050177, -0.00035934, 2.852e-05, -1.1782e-06),
    10: (1.84502, 0.0053352, -0.00067097, 5.2956e-05, -3.1954e-06),
    11: (1.0, 0.002699, 6.0612e-05, 1.638e-05, -6.4238e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.373, 3.5, 1.53996),  # 1
    (3.116, 3.32, None),
    (-6.975, 3.0, 1.804),
    (-8.529, 2.89, None),
    (0.0, 0.74, None),  # 5
    (5.841, 2.9, 1.48749),
    (-5.073, 0.27, None),
    (7.25, 1.2, 1.95906),
    (4.097, 0.24, None),
    (5.803, 3.57, 1.497),  # 10
    (15.15, 3.01, None),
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
