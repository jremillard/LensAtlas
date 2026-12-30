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
    2: (-0.37863, -0.00016581, 1.6435e-05, -1.8394e-06, 6.1707e-08),
    11: (-303.79, 0.00020133, 4.7595e-07, -2.1844e-08, 3.0723e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.537, 1.26, 1.58313),  # 1
    (4.856, 0.7, None),
    (7.452, 2.32, 1.883),
    (77.48, 2.25, None),
    (0.0, 2.21, None),  # 5
    (0.0, 0.88, None),
    (-5.057, 0.7, 1.92286),
    (-20.075, 2.96, 1.883),
    (-6.202, 0.13, None),
    (12.133, 2.62, 1.6935),  # 10
    (-88.411, 2.53, None),
    (0.0, 2.79, 1.51633),
    (0.0, 5.855573, None),  # 13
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
