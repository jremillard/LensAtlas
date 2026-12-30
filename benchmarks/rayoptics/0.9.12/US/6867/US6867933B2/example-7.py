"""Wide-angle lens for a digital camera that crops the picture, 4.62 mm, f/2, 110 degrees, example 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00326213, -0.000200416, 1.22278e-05, -2.41038e-07),
    2: (0.0, -0.00634284, -0.000323844, 4.44018e-05, -2.067e-06),
    11: (0.0, -0.00699119, 0.000732953, -0.00014984, 1.28862e-06),
    12: (0.0, -0.0211291, 0.00298869, -0.000477587, 2.47983e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.392, 1.836, 1.493),  # 1
    (3.994, 1.805, None),
    (-12.901, 2.412, 1.74102),
    (4.563, 1.126, None),
    (6.512, 3.0, 1.84966),  # 5
    (-10.038, 1.58, None),
    (0.0, 0.1, None),
    (5.32, 1.715, 1.71126),
    (-3.606, 1.0, 1.84671),
    (157.235, 2.145, None),  # 10
    (4.262, 1.682, 1.493),
    (4.913, 0.8, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.5, None),  # 14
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
