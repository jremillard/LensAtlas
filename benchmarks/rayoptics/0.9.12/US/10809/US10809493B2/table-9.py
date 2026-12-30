"""Wide-angle lens, 5 elements, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.002734, -0.0001051, -6.441e-06, 6.945e-07, -1.922e-08, 4.94e-11),
    2: (-1.23, 0.000652, -0.0007479, -9.899e-05, 5.398e-05, -6.672e-06, 2.843e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.989, 3.01, 1.814),  # 1
    (1.828, 3.212, None),
    (10.922, 4.052, 1.835),
    (-8.21, 1.049, None),
    (0.0, 0.1, None),  # 5
    (6.812, 2.75, 1.5),
    (-4.934, 0.116, None),
    (-4.794, 0.6, 1.946),
    (-15.086, 2.291, None),
    (6.907, 1.762, 1.883),  # 10
    (17.579, 2.057, None),  # 11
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
