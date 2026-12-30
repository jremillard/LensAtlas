"""Camera lens, 5 elements, 16.388 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.1556, 0.00022647, 9.1918e-06, 6.857e-08, 3.3074e-09, -4.1232e-11),
    2: (0.3357, 0.00017024, 5.4228e-06, -3.4714e-08, 3.6235e-09, -6.089e-11),
    9: (-68.3375, -0.00019147, -1.0386e-06, -6.1328e-07, 3.6869e-08, -8.2564e-10),
    10: (-200.0, 6.119e-05, -7.8046e-07, -3.3757e-07, 2.1435e-08, -3.7813e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.5055, 2.5773, 1.64),  # 1
    (-11.4787, -0.4026, None),
    (0.0, 6.7944, None),
    (36.0534, 2.5237, 1.62),
    (-14.8715, 0.1229, None),  # 5
    (10.1469, 3.529, 1.62),
    (-24.5102, 2.5312, 1.67),
    (6.9964, 2.635, None),
    (-75.5511, 4.3567, 1.74),
    (-246.5983, 1.0087, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 3.5664, None),  # 12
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
