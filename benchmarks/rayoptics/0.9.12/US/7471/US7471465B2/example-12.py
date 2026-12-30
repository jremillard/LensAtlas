"""Small fisheye lens, 5 elements, 0.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.04  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.006e-05, -9.094e-07, -1.45e-08, 4.52e-10),
    4: (0.0909, 0.00287, -7.51e-06, 7.866e-06, -7.428e-07),
    5: (0.0, -0.0006668, 1.684e-05, 1.689e-06, -7.958e-08),
    6: (-2.1245, 0.001453, 0.0005065, -6.029e-06, -6.009e-06),
    9: (1.1573, -0.179, -0.1381, -0.07804, 0.0),
    10: (-0.8995, 0.04363, 0.009781, 0.001891, 0.01721),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.273, 1.2, 1.6031),  # 1
    (8.789, 3.76, None),
    (37.036, 0.95, 1.5251),
    (6.341, 2.793, None),
    (-11.579, 0.907, 1.5251),  # 5
    (1.676, 1.08, None),
    (3.929, 7.0, 1.8467),
    (2.62, 0.1, None),
    (1.217, 2.426, 1.5163),
    (-1.343, 0.847, None),  # 10
    (0.0, 0.5, 1.5163),
    (0.0, 1.03, None),  # 12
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
