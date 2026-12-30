"""Zoom lens, 5 elements, 100 to 279.72 mm, f/3.1 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (412.98, 235.17),
    2: (51.7453, 422.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3213135, 1.155903e-08, -4.872768e-13, 6.174349e-18, 1.443784e-23),
    2: (-1.2735398, 1.613001e-07, 8.066306e-13, 5.609367e-19, 2.241208e-25),
    6: (0.1813229, -4.08095e-08, -2.6688e-13, -5.0528e-17, 1.286322e-21),
    7: (-4.066589, 6.657373e-08, 2.052605e-12, 4.855623e-17, 2.086729e-21),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (4185.409, 29.8, 1.50842),  # 1
        (81.763, 85.57, None),
        (163.769, 32.91, 1.76181),
        (216.153, d4, None),
        (0.0, 19.94, None),  # 5
        (118.49, 46.42, 1.50842),
        (-509.921, 31.35, None),
        (0.0, 16.98, 1.834),
        (92.971, 64.61, 1.48749),
        (-184.66, d10, None),  # 10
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
