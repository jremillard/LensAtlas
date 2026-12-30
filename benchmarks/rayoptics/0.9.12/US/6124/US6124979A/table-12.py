"""Wide projection lens for a liquid crystal television, 21.8 mm, F/1.5, table 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 545.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.2879517e-06, 8.7639087e-09, -2.2719882e-11, 1.4269029e-14),
    2: (1.3, 1.6894583e-06, 2.9198524e-08, -8.5027443e-11, 5.7101296e-14),
    18: (0.0, -1.5585945e-05, 3.1659045e-08, -7.1145922e-11, 4.4500651e-14),
    19: (0.0, 1.7234284e-05, 9.665686e-10, -5.0980983e-11, 3.7221772e-14),
    20: (0.0, 4.4669563e-05, -9.5786334e-08, 1.2278345e-10, -9.0550289e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.369, 4.55, 1.49345),  # 1
    (39.262, 12.589, None),
    (75.0, 3.0, 1.51877),
    (25.86, 7.447, None),
    (36.316, 3.0, 1.51877),  # 5
    (20.5, 11.155, None),
    (-99.227, 2.7, 1.51877),
    (392.03, 0.1949, None),
    (42.9, 5.7, 1.8553),
    (-486.55, 3.3, None),  # 10
    (-286.27, 4.9, 1.83945),
    (-39.499, 8.422, None),
    (-25.6, 3.0, 1.8553),
    (31.0, 18.5, 1.69988),
    (-34.9, 10.2, None),  # 15
    (56.144, 17.5, 1.62293),
    (-89.5, 12.553, None),
    (240.0, 5.7, 1.49345),
    (-42.5, 6.8, None),
    (-70.0, 3.3, 1.49345),  # 20
    (500.0, 0.0, 1.44712),
    (0.0, 6.5, 1.44712),
    (0.0, 0.9, 1.51877),
    (0.0, 6.7, 1.44712),
    (0.0, 4.1, 1.46624),  # 25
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
