"""Headset eyepiece, 2 elements, 21.09 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -2000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.55719, -3.7581e-06, -1.18256e-08, -1.19864e-11, 0.0),
    3: (0.0, 6.66609e-06, -2.61379e-09, 0.0, 0.0),
    4: (0.0, 6.50527e-07, 0.0, 0.0, 0.0),
    5: (-5.55719, -8.32895e-06, 7.90557e-09, -7.9573e-12, 4.08906e-15),
    6: (0.0, 6.50527e-07, 0.0, 0.0, 0.0),
    7: (0.0, 6.66609e-06, -2.61379e-09, 0.0, 0.0),
    8: (0.0, 6.50527e-07, 0.0, 0.0, 0.0),
    9: (-5.55719, -8.32895e-06, 7.90557e-09, -7.9573e-12, 4.08906e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 12.0, None),  # 1
    (-36.1989, 4.0, 1.68),
    (-60.519, 2.21, None),
    (-111.765, 8.5, 1.544),
    (-42.395, -8.5, "mirror"),  # 5
    (-111.765, -2.21, None),
    (-60.519, 2.21, "mirror"),
    (-111.765, 8.5, 1.544),
    (-42.395, 4.59, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 0.0, None),  # 11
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
