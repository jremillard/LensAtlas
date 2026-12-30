"""Disc reading optics, 3 lenses, NA 0.55, for a substrate of 1.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it
DISTANCE = 0.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (14.94238, 0.00016539, 6.9517e-05, 8.2519e-06, -4.6438e-06),
    7: (-0.54772, 0.00050718, 3.256e-05, -6.0919e-06, -1.6366e-06),
    8: (-21.8737, 0.0098897, -0.0029123, 0.00057052, -5.0245e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.0, 1.514546),  # 1
    (0.0, 21.9, None),
    (-10.2174, 1.0, 1.4981),
    (-23.0258, 1.0, None),
    (-156.0, 1.2, 1.87833),  # 5
    (-20.58, 3.06, None),
    (2.0282, 2.6, 1.4981),
    (-5.2236, 1.367, None),
    (0.0, 1.2, 1.58),  # 9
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
