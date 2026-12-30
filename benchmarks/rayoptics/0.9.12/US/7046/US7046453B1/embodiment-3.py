"""Zoom lens, 5 elements, 6.233 to 10.449 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.31  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (6.155, 0.226, 0.5),
    2: (2.675, 3.706, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (10.0, -0.00265236, -4.14322e-05, 4.44892e-05, -3.57411e-06, 1.04452e-07),
    2: (-17.93662, 0.0186584, -0.00548912, 0.00112657, -0.000119483, 5.46056e-06),
    7: (10.0, -0.00715584, -0.0207769, 0.0113479, -0.0124601, 0.00290921),
    8: (-10.0, -0.200784, -0.0916909, 0.00628447, -0.00151789, 0.000313116),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (15.146, 0.6, 1.53),  # 1
        (4.577, d2, None),
        (2.36, 1.303, 1.714),
        (-25.167, 0.269, None),
        (-18.123, 0.6, 1.806),  # 5
        (3.984, 0.353, None),
        (7.472, 0.6, 1.586),
        (3.999, d8, None),
        (0.0, 1.54, 1.517),
        (-6.65, 3.195, None),  # 10
        (0.0, 0.3, 1.517),
        (0.0, d12, None),  # 12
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
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
