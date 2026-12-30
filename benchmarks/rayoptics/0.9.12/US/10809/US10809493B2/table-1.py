"""Wide-angle lens, 5 elements, 5.06 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.74, -0.002233, -0.0001216, 2.454e-06, 2.981e-07, -1.416e-08, 1.881e-10),
    2: (-1.24, -0.000986, -0.0009995, 0.0001776, -1.276e-05, 4.989e-07, -6.325e-09),
    3: (1.68, -0.0001842, -3.919e-05, 6.007e-06, -6.635e-08, -9.174e-09, 0.0),
    4: (0.0, 0.0004887, -4.924e-05, 1.405e-05, -4.672e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.323, 2.905, 1.775),  # 1
    (2.01, 4.415, None),
    (8.905, 4.328, 1.814),
    (-10.547, 0.961, None),
    (0.0, 0.1, None),  # 5
    (7.473, 1.735, 1.5),
    (-5.415, 0.178, None),
    (-5.589, 0.6, 1.968),
    (-24.67, 2.944, None),
    (6.058, 1.537, 1.892),  # 10
    (10.063, 2.296, None),  # 11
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
