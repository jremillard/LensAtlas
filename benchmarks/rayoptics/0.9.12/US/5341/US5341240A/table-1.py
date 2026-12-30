"""Whole disposable endoscope with camera eyepiece, view turned by 25 degrees, 68 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 58
EPD = 0.14  # no value depends on it
DISTANCE = 10.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    6: (-1.026659, 0.00491, 0.00133746),
    7: (-1.026659, -0.00491, -0.00133746),
    17: (-1.317139, -2.69762e-05, 6.81709e-05),
    20: (-1.317139, 2.69762e-05, -6.81709e-05),
    29: (-1.317139, -2.69762e-05, 6.81709e-05),
    32: (-1.317139, 2.69762e-05, -6.81708e-05),
    41: (-1.317139, -2.69762e-05, 6.81709e-05),
    44: (-1.317139, 2.69762e-05, -6.81709e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.762, 1.744),  # 1
    (1.1765, 0.27, None),
    (0.0, 4.953, 1.564),
    (0.0, 0.127, None),
    (3.302, 2.286, 1.492),  # 5
    (-4.009124768, 0.356564, None),
    (4.009124768, 2.286, 1.492),
    (-3.302, 0.241087, None),
    (-7.12576, 1.651, 1.564),
    (4.94207, 1.674264, None),  # 10
    (0.0, 1.016, None),
    (0.0, 12.7, 1.66446),
    (0.0, 0.254, None),
    (9.233, 1.778, 1.564),
    (4.33469, 0.0, 1.56),  # 15
    (4.33469, 2.286, 1.492),
    (-8.248239001, 0.254, None),
    (0.0, 28.575, 1.66446),
    (0.0, 0.254, None),
    (8.248239001, 2.286, 1.492),  # 20
    (-4.33469, 0.0, 1.56),
    (-4.33469, 1.778, 1.564),
    (-9.233, 0.254, None),
    (0.0, 28.575, 1.66446),
    (0.0, 0.254, None),  # 25
    (9.233, 1.778, 1.564),
    (4.33469, 0.0, 1.56),
    (4.33469, 2.286, 1.492),
    (-8.248239001, 0.254, None),
    (0.0, 28.575, 1.66446),  # 30
    (0.0, 0.254, None),
    (8.248239001, 2.286, 1.492),
    (-4.33469, 0.0, 1.56),
    (-4.33469, 1.778, 1.564),
    (-9.233, 0.254, None),  # 35
    (0.0, 28.575, 1.66446),
    (0.0, 0.254, None),
    (9.233, 1.778, 1.564),
    (4.33469, 0.0, 1.56),
    (4.33469, 2.286, 1.492),  # 40
    (-8.248239001, 0.254, None),
    (0.0, 28.575, 1.66446),
    (0.0, 0.254, None),
    (8.248239001, 2.286, 1.492),
    (-4.33469, 0.0, 1.56),  # 45
    (-4.33469, 1.778, 1.564),
    (-9.233, 0.254, None),
    (0.0, 6.35, 1.66446),
    (0.0, 0.0, None),
    (0.0, 1.0, 1.5168),  # 50
    (0.0, 0.254, None),
    (0.0, 1.0, 1.5168),
    (0.0, 3.253251, None),
    (0.0, 2.54, None),
    (0.0, 2.032, 1.58913),  # 55
    (6.57332, 2.680977, 1.59551),
    (-14.12584, 22.223063, None),
    (0.0, 0.0, None),
    (9.82357, 4.572, 1.62041),
    (-3.81, 2.032, 1.744),  # 60
    (0.0, 3.623418, None),
    (8.60409, 3.81, 1.58913),
    (-8.60409, 3.621807, None),
    (-2.90783, 2.032, 1.78472),
    (0.0, 12.7, None),  # 65
    (0.0, 2.0, 1.4585),
    (0.0, 2.35, 1.5168),
    (0.0, 1.5, 1.4585),  # 68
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
out["bf"] = focus(lens)
print(json.dumps(out))
