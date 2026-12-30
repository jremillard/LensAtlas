"""Lens for a small camera with two plastic lenses, 4.09873 mm, F/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 0.21  # no value depends on it
DISTANCE = 503.622  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.13889, 0.0013599, 0.0021563, -0.0061775, 0.0024938, 2.6865e-05, -0.00014075),
    5: (-47.668, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.72577, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.9397, 5.08731, 1.59495),  # 1
    (1.5323, 2.89159, None),
    (0.0, 0.92114, None),
    (0.0, 0.18423, None),
    (6.0166, 2.21905, 1.49354),  # 5
    (-2.0489, 4.67874, None),  # 6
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
