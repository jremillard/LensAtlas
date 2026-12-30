"""Infrared lens, 4 elements, 2.83 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-7.0191, 0.15332, -0.18249, 0.10711, -0.20703, 0.17302, -0.23955),
    4: (-155.65, -0.041795, -0.17196, 0.07975, -0.4748, 0.83547, -0.5445),
    5: (1.483, -0.038858, -0.73173, 0.9157, -0.23758, 1.0634, -1.0539),
    6: (-0.13136, 0.62002, -1.8227, 2.1553, -1.3229, 0.87879, -0.3623),
    7: (-12.853, 0.66162, -1.5202, 1.8806, -1.9691, 1.4179, -0.43701),
    8: (-19.603, -0.16757, 0.29851, -0.32589, 0.080249, 0.056261, -0.024346),
    9: (-0.97252, -0.36933, 0.19276, -0.10443, 0.041127, -0.008549, 0.000682),
    10: (-0.83679, -0.3304, 0.12796, -0.042692, 0.00858, -0.000841, 1.7e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.121, None),  # 1
    (0.0, -0.121, None),
    (1.696, 0.456, 1.6235),
    (7.959, 0.507, None),
    (-2.048, 0.312, 1.6235),  # 5
    (-2.024, 0.209, None),
    (-1.24, 0.537, 1.6235),
    (-1.757, 0.112, None),
    (0.965, 0.578, 1.6235),
    (0.989, 0.703, None),  # 10
    (0.0, 0.3, 1.517),
    (0.0, 0.365, None),  # 12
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
