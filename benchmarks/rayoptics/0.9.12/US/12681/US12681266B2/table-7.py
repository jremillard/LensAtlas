"""Camera lens, 5 elements, 27 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (3.28, 0.000671, 7.14e-05, 2.56e-05, 3.37e-06, -6.74e-07, -1.65e-07, 2.56e-08, -4.41e-09, 5.4e-10),
    5: (10.4, -0.000601, 0.000667, -2.28e-05, 2.86e-06, 4.38e-06, 1.09e-06, -2.43e-07, -2.36e-07, 4.27e-08),
    6: (8.71, -4.2e-05, 1.35e-05, 3.84e-06, 3.28e-08, -1.37e-08, -4.37e-08, 0.0, 0.0, 0.0),
    7: (-61.0, -4.18e-05, 1.42e-05, 3.39e-06, 6.46e-07, -1.66e-07, -4.15e-08, 0.0, 0.0, 0.0),
    8: (0.0, -0.00206, 0.00282, -0.000911, 0.00046, -0.000116, 1.66e-05, -6.94e-07, -1.22e-07, 7.56e-09),
    9: (18.8, -0.000519, 0.0018, -7.19e-05, 0.000302, -0.000137, 3.02e-05, -2.02e-06, -8.31e-08, 2.39e-08),
    10: (45.6, -0.0112, -0.000382, 0.00047, -8.75e-05, 1.5e-05, -5.86e-06, -4.42e-07, 4.68e-07, -1.05e-08),
    11: (0.0, -0.00887, 0.000461, -0.00053, 0.000223, -2.67e-05, -5.36e-06, 9.39e-07, 1.55e-07, -2.65e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (4.7768, 2.0, 1.497),
    (34.528, 2.87, None),
    (-8.0313, 1.322, 1.639),
    (15.0265, 0.5, None),  # 5
    (-30.1374, 1.0, 1.544),
    (55.3761, 1.044, None),
    (-89.2355, 0.8, 1.661),
    (-9.2015, 0.139, None),
    (-13.8374, 1.0, 1.535),  # 10
    (-15.4629, 10.0, None),
    (0.0, 0.21, 1.518),
    (0.0, 3.975, None),  # 13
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
print(json.dumps(out))
