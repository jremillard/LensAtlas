"""Wide-angle lens for a digital camera that crops the picture, 4.72 mm, f/2.8, 110 degrees, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0127873, -0.00384221, 0.00060876, -2.84514e-05),
    2: (0.0, -0.0430295, -0.0115384, 0.00659233, -0.00127669),
    9: (0.0, -0.0270423, 0.00787697, -0.00165341, 0.000137393),
    10: (0.0, -0.0926774, 0.0196628, -0.00247074, 0.000145771),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.79, 2.011, 1.493),  # 1
    (1.968, 0.729, None),
    (-56.369, 1.226, 1.62406),
    (-4.224, 0.701, None),
    (0.0, 0.1, None),  # 5
    (4.523, 1.885, 1.69829),
    (-3.0, 1.0, 1.7985),
    (92.203, 0.229, None),
    (4.149, 1.519, 1.493),
    (8.413, 0.8, None),  # 10
    (0.0, 0.3, 1.5168),
    (0.0, 0.5, None),  # 12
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
