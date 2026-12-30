"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.09831, -0.00032578, -1.2959e-06, -2.5238e-07, -2.7034e-08),
    7: (-0.36775, 0.00095732, -3.3435e-05, -2.1182e-08, -4.986e-09),
    10: (2.01855, 0.0023544, -9.0375e-05, 1.6729e-06, -3.4429e-07),
    11: (-757.21817, 0.0021657, 2.6792e-05, 1.7784e-06, -1.9782e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.07, 1.2, 1.6223),  # 1
    (4.416, 5.58, None),
    (-5.48, 3.0, 1.816),
    (-7.246, 1.98, None),
    (0.0, 0.1, None),  # 5
    (7.684, 3.08, 1.618),
    (-11.719, 1.54, None),
    (8.976, 1.2, 1.95906),
    (4.626, 0.27, None),
    (6.837, 2.32, 1.53775),  # 10
    (-66.253, 5.51, None),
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
