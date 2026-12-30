"""Fast zoom lens with a molded rear group, 1.7 to 3.4 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.086  # no value depends on it

POSITIONS = {  # d4, d8
    1: (3.095902, 0.04882453),
    2: (0.1097721, 3.03466),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.0, -0.002192, -0.001882, 0.001028, -9.061e-05),
    4: (0.0, 0.0, -0.003323, 0.0001121, 0.0008006, -8.886e-05),
    5: (0.0, 0.0, 0.02534, -0.0001669, -0.0002207, -2.233e-05),
    8: (0.0, 0.0, 0.003035, 0.02305, -0.002656, 0.001501),
    9: (0.0, 0.0, -0.07564, -0.1525, 0.2919, -0.4144),
    10: (0.0, 0.0, 0.6611, -1.267, 6.86, -12.86),
    11: (0.0, -0.9991, 1.145, -4.218, 21.14, -34.56),
    12: (0.0, -0.2285, -0.4463, -2.304, 8.371, -18.33),
    13: (0.0, 0.0, -0.7106, -1.277, 5.748, -6.939),
    14: (0.0, 0.0, -1.852, 3.752, -2.818, 0.9606),
    15: (0.0, 0.4195, 0.1774, -0.8167, 1.6, -1.214),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (21.01981, 0.3053034, 1.481),  # 1
        (0.0, 0.2643123, 1.525),
        (0.0, 0.2489378, 1.481),
        (-6.841404, d4, None),
        (-3.589125, 0.02, 1.481),  # 5
        (0.0, 0.4, 1.525),
        (0.0, 0.02, 1.481),
        (5.261591, d8, None),
        (0.8309022, 0.6992978, 1.37),
        (7.037158, 0.4, 1.62),  # 10
        (0.6283516, 0.5053543, 1.37),
        (-4.590466, 0.6746035, 1.62),
        (-0.9448569, 0.5489904, 1.37),
        (36.82564, 0.1480326, 1.62),
        (3.515415, 0.5700821, 1.37),  # 15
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["image"] = focus(lens)
out["ftele"] = None  # this program cannot calculate it
print(json.dumps(out))
