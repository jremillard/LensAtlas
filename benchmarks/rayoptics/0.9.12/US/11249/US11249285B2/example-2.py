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
    6: (0.06867, -0.000340959, 2.39255e-06, -2.03951e-06, -5.59601e-08),
    7: (-3.66204, 0.00112755, -8.35946e-05, 7.18843e-07, -8.40703e-08),
    10: (2.38236, 0.00310131, -0.00018845, 4.20285e-06, -2.32709e-07),
    11: (-18.4492, 0.00186449, 3.46051e-05, 1.1883e-06, -3.7539e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.303, 1.2, 1.51633),  # 1
    (3.676, 3.68, None),
    (-4.559, 3.0, 1.816),
    (-6.494, 1.31, None),
    (0.0, 0.1, None),  # 5
    (7.32, 2.65, 1.51823),
    (-8.687, 1.17, None),
    (10.795, 1.2, 1.95906),
    (5.541, 0.16, None),
    (7.511, 2.77, 1.497),  # 10
    (-15.372, 6.25, None),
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
