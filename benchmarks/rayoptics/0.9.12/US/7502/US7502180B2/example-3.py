"""Fisheye lens, 5 elements, 1.48 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.074  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-11.6715, 0.0131766, -0.00356204, 0.0001563, 3.28622e-05),
    11: (0.8832, 0.0014234, 0.00180518, -0.000480072, 4.08437e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.652, 1.0, 1.834),  # 1
    (2.945, 3.84, None),
    (-4.9, 5.0, 1.84666),
    (-7.2, 7.29, None),
    (0.0, 2.16, None),  # 5
    (3.023, 2.41, 1.51633),
    (-5.915, 0.75, None),
    (-2.749, 1.0, 1.84666),
    (23.874, 0.2, None),
    (3.881, 1.55, 1.52542),  # 10
    (-4.097, 0.73, None),
    (0.0, 2.5, 1.54771),
    (0.0, 0.5, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.5, None),  # 15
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
out["f1_over_f"] = None  # this program cannot calculate it
print(json.dumps(out))
