"""Projection lens for a television tube, 85.7 mm, F/1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1046.94  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.559922, -2.23052e-07, -2.78479e-10, 2.41274e-13, -7.3914e-17),
    4: (0.628784, 2.7176e-07, -6.81491e-11, 2.63547e-13, -3.51497e-17),
    11: (5.125409, 1.73316e-07, 8.91542e-10, 2.62521e-13, 6.68171e-17),
    12: (-2.94098, -1.35126e-07, 1.43807e-10, 7.21082e-13, -2.2307e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (160.0, 6.61, 1.58913),  # 1
    (247.6416, 0.22, None),
    (77.35043, 6.63, 1.49197),
    (137.85712, 15.2, None),
    (200.0, 3.8, 1.62004),  # 5
    (98.23767, 5.27, None),
    (75.00398, 13.86, 1.58913),
    (-2262.5386, 3.5, None),
    (1636.06476, 9.9, 1.5168),
    (-109.13813, 15.25, None),  # 10
    (-111.94447, 6.53, 1.49197),
    (-67.33752, 27.18, None),
    (-40.6764, 4.5, 1.62004),
    (-44.71298, 7.1, 1.425),
    (0.0, 14.1, 1.53738),  # 15
    (-350.0, 0.0, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
