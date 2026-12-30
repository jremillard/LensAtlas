"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.04523, -0.000347616, -2.28025e-06, -3.31707e-07, -6.09738e-08),
    7: (-0.5085, 0.000969496, -3.50464e-05, -3.07315e-07, -2.38562e-08),
    10: (1.98738, 0.00223519, -8.94522e-05, -8.8395e-07, -3.5138e-07),
    11: (-101.648, 0.00182948, 3.19649e-05, 3.65492e-06, -5.45364e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.166, 1.2, 1.713),  # 1
    (4.109, 5.53, None),
    (-4.819, 2.67, 1.816),
    (-6.196, 0.78, None),
    (0.0, 0.1, None),  # 5
    (7.084, 2.52, 1.618),
    (-12.006, 1.49, None),
    (9.642, 1.2, 1.95906),
    (4.611, 0.3, None),
    (6.873, 2.39, 1.51633),  # 10
    (-26.522, 5.3, None),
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
