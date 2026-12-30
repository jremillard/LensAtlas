"""Projection lens, 13 elements, 7.158 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.77, 3.92e-06, -6.11e-09, 7.11e-12, -4.44e-15, 1.53e-18, -2.16e-22),
    2: (-1.16, 1e-05, -9.76e-09, -1.68e-12, -2.83e-15, 5.99e-18, -2.03e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (57.1506, 5.481546, 1.491756),  # 1
    (19.36111, 13.63087, None),
    (38.78057, 3.304252, 1.693186),
    (18.77268, 17.83565, None),
    (-65.7136, 1.601909, 1.810747),  # 5
    (25.06597, 17.24127, None),
    (56.48923, 1.600779, 1.846047),
    (25.50005, 12.45584, 1.687334),
    (-84.9628, 0.12708, None),
    (27.43156, 9.539539, 1.54573),  # 10
    (-220.912, 1.427697, None),
    (23.56202, 1.6, 1.804001),
    (14.47354, 2.660639, None),
    (22.18387, 3.708987, 1.64826),
    (43.90591, 5.571267, None),  # 15
    (34.04832, 4.661462, 1.512587),
    (-15.7668, 2.767975, 1.804),
    (17.93661, 7.2, 1.497088),
    (-23.7872, 0.1, None),
    (0.0, 0.281594, None),  # 20
    (37.69937, 1.6, 1.832924),
    (16.28095, 5.118393, 1.497001),
    (-19.2928, 21.5, None),
    (0.0, 3.0, 1.48749),
    (0.0, 0.483, None),  # 25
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
