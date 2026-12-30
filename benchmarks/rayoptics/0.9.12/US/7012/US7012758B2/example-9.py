"""Wide-angle projection lens for a mirror chip, 7.14 mm, F/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.88976, -1.7115e-05, -2.42336e-08, -1.11192e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (48.4482, 2.3, 1.623),  # 1
    (24.8647, 7.8107, None),
    (39.2802, 1.7, 1.6584),
    (20.0139, 6.5493, None),
    (25.6996, 2.5, 1.5305),  # 5
    (11.892, 58.0282, None),
    (88.418, 2.4184, 1.7552),
    (-117.869, 0.6847, None),
    (31.23, 2.4112, 1.5814),
    (123.135, 12.7398, None),  # 10
    (0.0, 0.5901, None),
    (-27.6918, 1.0, 1.8061),
    (29.6722, 0.25, None),
    (41.3196, 2.9504, 1.4875),
    (-17.8513, 15.1824, None),  # 15
    (-132.455, 1.0, 1.8061),
    (22.3135, 6.1843, 1.4875),
    (-27.4063, 0.2, None),
    (30.4105, 3.8739, 1.4875),
    (-222.224, 0.2, None),  # 20
    (80.8975, 3.713, 1.497),
    (-40.6357, 2.0082, None),
    (0.0, 21.41, 1.5168),
    (0.0, 3.5, None),
    (0.0, 3.0, 1.5085),  # 25
    (0.0, 0.5, None),  # 26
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
