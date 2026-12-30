"""Wide-angle lens, 8 elements, 1.693 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00075025, -1.2247e-05, 0.0, 0.0),
    8: (1.4859, 0.00068766, -8.8345e-07, 0.0, 0.0),
    15: (0.3253, -0.002393, 4.826e-05, 0.0, 0.0),
    16: (0.0, 0.0019477, 8.042e-05, -8.9e-06, 6.4376e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.612, 1.0, 1.816),  # 1
    (6.863, 2.81, None),
    (14.662, 0.9, 1.816),
    (4.664, 3.057, None),
    (-24.071, 0.8, 1.8061),  # 5
    (7.109, 0.917, None),
    (26.046, 3.0, 1.92286),
    (-8.393, 4.874, None),
    (0.0, 0.1, None),
    (10.41, 1.0, 1.58913),  # 10
    (-6.396, 0.771, None),
    (-5.002, 0.7, 1.84666),
    (4.527, 1.771, 1.62041),
    (-60.009, 0.1, None),
    (8.0, 3.2, 1.6968),  # 15
    (-4.236, 1.0, None),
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
