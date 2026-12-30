"""Projection television lens, 8 lenses, f = 225.26 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.687365, -9.12506e-09, 2.03544e-12, 4.28183e-16, -3.6383e-20),
    4: (-5.0, 1.52974e-08, 2.0886e-12, 5.65702e-16, -4.66508e-20),
    13: (5.0, -3.14076e-07, -1.97298e-11, -2.62972e-16, -1.69916e-19),
    14: (5.0, -2.56971e-07, -2.63674e-11, 1.67385e-15, -1.3942e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (167.65468, 31.605226, 1.59149),  # 1
    (622.3237, 2.205591, None),
    (268.86298, 12.0, 1.49413),
    (483.70865, 25.597503, None),
    (-1266.27954, 7.36588, 1.62421),  # 5
    (146.44555, 32.048865, None),
    (189.32267, 45.0, 1.59149),
    (-293.96496, 1.185383, None),
    (-385.27437, 4.0, 1.62421),
    (1172.48926, 16.134492, None),  # 10
    (234.53532, 45.0, 1.59149),
    (-540.27013, 82.658249, None),
    (-586.84532, 18.0, 1.49413),
    (-466.0697, 35.56828, None),
    (-121.36842, 6.388897, 1.62421),  # 15
    (0.0, 15.0, 1.40186),
    (0.0, 11.0, 1.53968),
    (0.0, 0.0, None),  # 18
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
