"""Camera lens, 6 elements, 10 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.37226, -0.00014252, 1.9507e-05, -2.1007e-06, 7.4254e-08),
    11: (-225.57, 0.00018293, -2.6743e-08, -1.5786e-09, -6.9053e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.774, 1.27, 1.58313),  # 1
    (4.237, 0.72, None),
    (6.031, 2.38, 1.883),
    (17.869, 2.38, None),
    (0.0, 1.01, None),  # 5
    (0.0, 0.68, None),
    (-4.673, 0.7, 1.92286),
    (-23.842, 3.02, 1.883),
    (-6.165, 0.13, None),
    (11.685, 2.75, 1.7433),  # 10
    (-60.196, 2.54, None),
    (0.0, 2.8, 1.51633),
    (0.0, 4.418023, None),  # 13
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
