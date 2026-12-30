"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.11 to 4.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.72, 10.94, 2.76, 2.86),
    2: (5.33, 3.89, 8.08, 3.05),
    3: (13.27, 0.69, 10.07, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000234682, -7.08038e-06, 1.2539e-07, -9.36786e-10),
    6: (0.0, 0.000152904, 2.55798e-05, -1.41637e-06, 2.87416e-08),
    9: (4.725, -0.000274195, -1.46147e-06, -1.44866e-07, 0.0),
    11: (0.0, -0.000907011, 6.109e-06, -3.38866e-06, 4.78449e-07),
    12: (0.0, 0.000563212, 2.36073e-05, -6.03623e-06, 8.0828e-07),
    16: (0.0, 1.27541e-05, 1.11474e-05, -3.87618e-07, 6.24145e-09),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (21.524, 0.8, 1.92286),  # 1
        (15.99, 0.25, None),
        (18.038, 3.04, 1.804),
        (1821.002, d4, None),
        (-46.956, 0.79, 1.8061),  # 5
        (5.863, 2.76, None),
        (-178.037, 1.9, 1.92286),
        (-14.34, 0.67, 1.8061),
        (-72.767, d9, None),
        (0.0, 0.1, None),  # 10
        (5.47, 2.7, 1.58913),
        (-11.162, 0.1, None),
        (5.576, 1.36, 1.59201),
        (13.756, 0.8, 2.00069),
        (3.493, d15, None),  # 15
        (19.52, 2.07, 1.7433),
        (-27.248, d17, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.36, None),  # 21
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
