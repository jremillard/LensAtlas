"""Wide-angle lens, 8 elements, 10.19 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.28068e-06, 1.17264e-06, 1.26655e-08, -3.07829e-10),
    2: (0.0, 0.000215124, 5.25881e-06, -6.21104e-08, 4.63043e-10),
    15: (0.0, -0.00284723, 2.80342e-05, 0.0, 0.0),
    16: (0.0, -0.00224242, -2.60492e-05, 0.0, 0.0),
    17: (0.0, -0.00221403, 3.30765e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.053, 3.5, 1.5316),  # 1
    (29.092, 3.54, None),
    (75.292, 2.9, 2.001),
    (6.864, 8.58, None),
    (27.784, 0.5, 1.83481),  # 5
    (8.223, 0.1, None),
    (9.912, 2.17, 1.5927),
    (-9.576, 2.96, None),
    (0.0, 1.73, None),
    (11.755, 2.35, 1.497),  # 10
    (-8.572, 3.94, None),
    (-4.812, 1.4, 1.95906),
    (-19.811, 0.1, None),
    (20.63, 4.0, 1.5316),
    (-117.854, 0.1, None),  # 15
    (6.463, 2.48, 1.5316),
    (2532.55, 2.37, None),
    (0.0, 1.0, 1.51633),
    (0.0, 1.0, None),  # 19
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[16:-1])
print(json.dumps(out))
