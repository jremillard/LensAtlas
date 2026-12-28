"""US20150316753A9/embodiment-1: zoom lens, 9 elements, 16.48 to 48.5 mm, f/3.61 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d4, d14, d16, d18
    1: (16.48, 3.61, 23.043, 3.325, 3.775, 13.817),
    2: (28.2, 4.77, 10.23, 4.565, 5.594, 20.784),
    3: (48.5, 5.77, 0.8, 9.669, 6.41, 26.837),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-0.083258, -1.2058e-05, -3.9503e-07, 3.1552e-09, -2.6164e-11),
    5: (0.0, -6.3285e-06, -5.1744e-07, 1.0598e-08, -2.0601e-10),
    6: (0.0, 2.3738e-06, -2.1246e-07, 6.8489e-10, -7.7144e-11),
    16: (-0.890962, 6.1843e-05, -2.7882e-07, -1.0586e-09, 1.0602e-11),
    17: (0.0, -8.8132e-05, 7.6707e-07, -8.7771e-09, 7.0405e-11),
    18: (0.0, -9e-05, 6.3117e-07, -8.4535e-09, 6.5005e-11),
}  # fmt: skip


def rows(d4, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (172.566, 1.08, (1.883, 40.8)),  # 1
        (12.058, 4.0, None),
        (19.766, 2.018, (2.00272, 19.32)),
        (32.048, d4, None),
        (13.01, 2.283, (1.6935, 53.2)),  # 5
        (199, 1.5, None),
        (0.0, 0.5, None),  # 7: stop
        (11.062, 3.353, (1.497, 81.61)),
        (-31.892, 0.7, (1.834, 37.34)),
        (8.85, 1.526, None),  # 10
        (15.567, 2.5, (1.48749, 70.44)),
        (-34.265, 0.5, None),
        (24.398, 1.601, (1.48749, 70.44)),
        (-351.765, d14, None),
        (-24.72, 0.79, (1.6968, 55.46)),  # 15
        (30.038, d16, None),
        (93.933, 2.19, (1.8061, 40.73)),
        (-60.132, d18, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
