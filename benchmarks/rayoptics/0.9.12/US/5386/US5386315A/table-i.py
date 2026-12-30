"""Low light lens for near infrared, 20 mm F/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 800.0  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (8.96959, 1.150413521299e-05, -1.459950229559e-07, -5.096886565018e-11, 4.256615968992e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (76.9493, 4.064, 1.453322),  # 1
    (72.8853, 7.112, None),
    (35.114992, 3.999992, 1.681792),
    (17.810988, 11.928221, None),
    (31.901384, 3.944, 1.764913),  # 5
    (93.5736, 6.075248, None),
    (0.0, 2.032, 1.51078),
    (0.0, 3.069742, None),
    (0.0, 2.9464, None),
    (20.599908, 7.0, 1.681792),  # 10
    (-20.600162, 2.1375, 1.764913),
    (16.462756, 2.661412, None),
    (20.600162, 5.5, 1.681792),
    (-34.8361, 0.127, None),
    (11.647678, 3.5625, 1.681792),  # 15
    (10.276078, 2.54, None),
    (19.70532, 2.5, 2.524186),
    (27.673808, 1.0, None),
    (35.114992, 1.75, 2.524186),
    (17.810988, 3.0, None),  # 20
    (0.0, 5.6, 1.453322),
    (0.0, 0.0, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["back_focus"] = focus(lens)
print(json.dumps(out))
