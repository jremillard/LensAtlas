"""Camera lens, 4 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-0.00780476, 0.00315832, 0.0, -7.66356e-07, -1.74668e-07, 3.54579e-09, 1.44634e-10, 3.29743e-12, 6.57642e-14, 1.26429e-15),
    6: (-0.0247636, 0.000330124, 0.0, 1.17172e-07, 3.92609e-09, 7.15251e-11, 1.02301e-12, 1.29894e-14, 0.0, 1.75108e-18),
    8: (-1.16547, 0.00100707, -5.21807e-06, -5.18492e-06, -2.10518e-07, 7.36724e-10, 4.91282e-11, -1.08889e-11, -1.40018e-13, -7.25212e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.32, 8.33, 1.60311),  # 1
    (55.337, 3.24, None),
    (-54.13, 1.62, 1.84666),
    (96.987, 3.64, None),
    (73.386, 6.33, 1.62004),  # 5
    (-47.064, 21.79, None),
    (-17.232, 2.59, 1.51633),
    (-27.933, 45.99, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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
