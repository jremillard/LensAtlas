"""Wide-angle lens for a digital camera that crops the picture, 4.72 mm, f/2.8, 110 degrees, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00829738, -0.00136484, -0.000228964, 2.7229e-05),
    4: (0.0, -0.0404258, -0.0211476, 0.00957667, -0.00217707),
    11: (0.0, -0.018245, 0.00428736, -0.000739027, 6.11585e-05),
    12: (0.0, -0.0719439, 0.0155023, -0.00180339, 0.000121327),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.185, 1.0, 1.81083),  # 1
    (6.801, 0.5, None),
    (3.166, 2.442, 1.85),
    (1.782, 0.431, None),
    (31.3, 1.236, 1.68044),  # 5
    (-3.947, 0.533, None),
    (0.0, 0.1, None),
    (4.602, 1.869, 1.7545),
    (-3.0, 1.0, 1.7985),
    (16.816, 0.069, None),  # 10
    (3.391, 1.72, 1.493),
    (44.496, 0.8, None),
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
