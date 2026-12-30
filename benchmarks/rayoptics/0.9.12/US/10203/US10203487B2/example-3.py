"""Wide-angle lens, 8 elements, 1.69 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -2.0231e-05, 0.00015191, -8.0932e-07),
    10: (-0.7927, 0.00072589, 5.2675e-05, 0.0),
    15: (-9.044, 0.00029563, -1.24e-05, 0.0),
    16: (-0.4264, 0.0019975, -1.7495e-05, 1.7823e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.612, 1.0, 1.816),  # 1
    (6.588, 2.634, None),
    (13.352, 0.9, 1.816),
    (4.33, 2.519, None),
    (337.762, 0.8, 1.83481),  # 5
    (5.571, 1.821, None),
    (27.505, 2.0, 1.92286),
    (-8.81, 2.226, None),
    (-9.957, 1.604, 1.55332),
    (-4.809, 1.131, None),  # 10
    (0.0, 1.581, None),
    (-9.179, 0.7, 1.92286),
    (6.161, 2.084, 1.618),
    (-10.068, 0.2, None),
    (7.493, 3.8, 1.55332),  # 15
    (-3.937, 1.0, None),
    (0.0, 1.8, 1.51633),
    (0.0, 3.0, None),  # 18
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
