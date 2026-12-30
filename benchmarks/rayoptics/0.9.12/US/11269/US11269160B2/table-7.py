"""Camera lens, 7 elements, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.000145, -9.21e-07, 3.86e-09),
    6: (0.0, -0.000266, -2.74e-06, -1.57e-10),
    14: (0.0, -3.42e-05, 5.8e-08, -1.51e-10),
    15: (0.0, 2.56e-05, 3.35e-08, 1.96e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.452, 6.869, 1.773),  # 1
    (72.243, 0.1, None),
    (20.0, 3.123, 1.517),
    (9.181, 1.977, None),
    (13.973, 3.508, 1.822),  # 5
    (7.921, 2.934, None),
    (0.0, 3.647, None),
    (-11.656, 3.94, 1.803),
    (-13.614, 0.1, None),
    (31.021, 5.152, 1.804),  # 10
    (-14.842, 0.0, None),
    (-14.842, 1.2, 1.741),
    (25.364, 2.476, None),
    (26.145, 7.673, 1.694),
    (-16.889, 3.0, None),  # 15
    (0.0, 0.4, 1.517),
    (0.0, 3.0, None),
    (0.0, 0.5, 1.517),
    (0.0, 10.403, None),  # 19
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
