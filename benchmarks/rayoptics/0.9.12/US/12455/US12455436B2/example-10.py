"""Wide-angle lens, 4 elements, 0.354 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.018  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.17621, -5.77792, 10.3676, 13.2289, -81.7297, 135.036),
    4: (-3.65468, -8.49863, -21.6459, 657.77, -3616.4, 6945.05, 0.0),
    5: (-1.01029, -17.361, 122.784, -2898.19, 28250.9, -72580.0, 0.0),
    9: (-18.5233, -57.9919, 2920.2, -91881.1, 1754870.0, -18131600.0, 76807900.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-0.6586, 0.086, 1.51),  # 1
    (0.0, 0.2, 1.51),
    (0.0, 0.1, 1.51),
    (0.2155, 0.113, None),
    (0.1879, 0.131, 1.51),  # 5
    (0.0, 0.335, 1.51),
    (0.0, 0.211, 1.51),
    (0.0, 0.231, 1.51),
    (-0.2844, 0.131, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.07989, None),  # 11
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
