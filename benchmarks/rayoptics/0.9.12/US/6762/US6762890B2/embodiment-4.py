"""Camera lens, 4 elements, 6.88 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.8592, 0.00509878, -0.000471739, 1.08829e-05, 8.21771e-08),
    2: (1.42457, 0.00400232, 0.000286865, -2.53512e-07, 6.94331e-09),
    9: (-1.025531, -0.00256371, -0.000188366, 4.7528e-06, -1.95777e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (33.822, 0.6, 1.56865),  # 1
    (3.5, 0.45, None),
    (0.0, 1.082, None),
    (4.963, 1.925, 1.883),
    (-4.963, 0.431, None),  # 5
    (-3.5, 0.5, 1.76182),
    (5.822, 0.213, None),
    (35.772, 1.7, 1.56865),
    (-2.981, 6.679, None),
    (0.0, 1.3, 1.5168),  # 10
    (0.0, 0.008223419, None),  # 11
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
