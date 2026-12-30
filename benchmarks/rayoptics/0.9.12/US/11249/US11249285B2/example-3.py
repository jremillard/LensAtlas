"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.4648, -3.2358e-05, -1.1609e-05, -1.0817e-06, -2.9267e-08),
    7: (0.0, -0.00055985, 1.5982e-05, -2.0882e-06, 0.0),
    10: (-2.5229, 0.00063648, 1.7058e-05, -1.8201e-06, -5.8648e-08),
    11: (1.0, 0.00054872, -2.7694e-05, 3.9109e-06, -3.03e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.402, 3.5, 1.48749),  # 1
    (3.503, 3.2, None),
    (-4.704, 3.47, 1.804),
    (-8.424, 0.1, None),
    (0.0, 0.1, None),  # 5
    (17.081, 2.2, 1.603),
    (-18.466, 0.1, None),
    (10.273, 2.62, 1.95906),
    (5.74, 0.1, None),
    (5.203, 3.3, 1.51633),  # 10
    (-8.214, 8.28, None),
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
