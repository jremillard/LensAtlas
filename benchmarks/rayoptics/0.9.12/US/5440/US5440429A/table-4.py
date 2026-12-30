"""Projection lens for a television tube, 78.0278 mm, F/1.012. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-11.977921, 1.05381e-06, -2.94018e-09, 1.24525e-12, -1.75007e-16),
    2: (-5.861024, 1.86947e-07, -8.9431e-10, 6.59977e-13, -1.34961e-16),
    3: (12.982876, 9.3304e-07, 5.17732e-10, 5.81935e-14, -1.13694e-16),
    4: (-9.763245, 1.19932e-07, 1.77207e-10, 1.32072e-13, -7.52111e-17),
    7: (-3.887679, -3.47931e-06, -9.10467e-10, 1.18679e-12, -2.28174e-16),
    8: (-2.882595, -2.33934e-06, -5.71079e-10, 1.185e-12, -1.69237e-16),
    11: (-0.460713, 0.0, 0.0, 0.0, 0.0),
    12: (-0.15, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (75.6702, 5.17, 1.492),  # 1
    (85.1557, 16.506, None),
    (-587.5936, 6.17, 1.492),
    (-296.0681, 0.1, None),
    (69.1831, 22.04, 1.517),  # 5
    (-165.8506, 12.5647, None),
    (85.8328, 4.0, 1.492),
    (67.7547, 4.478, None),
    (370.7782, 11.72, 1.517),
    (-91.4903, 26.6999, None),  # 10
    (-35.8282, 4.1, 1.492),
    (-43.0, 10.0, 1.423),
    (0.0, 13.1, 1.551),
    (-350.0, 0.0, None),  # 14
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
