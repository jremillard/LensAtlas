"""Wide-angle camera lens without ghost images, f/2.8, example 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.028447, 0.027459, -0.020662, 0.0056636),
    4: (0.0, -0.082438, -0.084727, 0.07059, -0.12894),
    11: (0.0, -0.038285, -0.0026958, 0.0, 0.0),
    12: (0.0, 0.0066234, -0.0009178, 0.00042182, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.62, 0.43, 1.73),  # 1
    (1.37, 0.9, None),
    (8.05, 0.27, 1.53),
    (1.04, 0.5, None),
    (3.36, 1.65, 1.92),  # 5
    (0.0, 0.06, None),
    (0.0, 0.36, None),
    (5.69, 1.21, 1.73),
    (-1.22, 0.18, 1.92),
    (-2.63, 0.04, None),  # 10
    (0.0, 0.7, 1.53),
    (-1.93, 0.55, None),
    (0.0, 0.18, 1.52),
    (0.0, 1.37, None),
    (0.0, 0.18, 1.52),  # 15
    (0.0, 0.19, None),  # 16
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
out["bf"] = focus(lens)
print(json.dumps(out))
