"""Headset eyepiece, 3 elements, 18.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.69732e-07, -4.58512e-10, 1.04438e-12, -1.18179e-15, 5.77673e-19),
    10: (0.0, 1.69732e-07, -4.58512e-10, 1.04438e-12, -1.18179e-15, 5.77673e-19),
    11: (0.0, 2.90606e-05, -6.94977e-08, 9.77055e-11, -7.27403e-14, 1.95997e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, None),  # 1
    (0.0, 0.2, 1.49),
    (0.0, 0.1, 1.51),
    (0.0, 0.2, 1.58),
    (0.0, 9.6, 1.544),  # 5
    (-61.371, -9.6, "mirror"),
    (0.0, -0.2, 1.58),
    (0.0, 0.2, "mirror"),
    (0.0, 9.6, 1.544),
    (-61.371, 3.0, 1.66),  # 10
    (-63.802, 4.46, None),
    (54.4, 0.2, 1.58),
    (54.2, 0.2, 1.49),
    (54.0, 0.7, 1.51633),
    (53.3, 0.0, None),  # 15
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
