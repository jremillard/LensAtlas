"""Magnifier for a small display, 3 aspheric elements, 13 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.65  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.212676, 0.0, 0.0, 0.0, 0.0),
    5: (-0.7743398, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0004399801, 4.799854e-06, -3.529413e-07, 8.495183e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 17.0, None),  # 1
    (6.3194, 3.38, 1.492),
    (-104.3823, 0.181, None),
    (32.1466, 1.449, 1.583),
    (4.3782, 1.053, None),  # 5
    (6.9618, 3.698, 1.492),
    (-11.5122, 2.444, None),
    (0.0, 0.33, 1.55),
    (0.0, 4.635, None),
    (0.0, 0.725, 1.57),  # 10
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
