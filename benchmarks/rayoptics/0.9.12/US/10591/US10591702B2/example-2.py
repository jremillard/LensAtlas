"""Camera lens, 11 elements, 46.321 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    16: (0.0, 1.8484096e-06, -9.1303858e-07, 7.124057e-08, 9.3424353e-10, -3.140536e-10, 8.6032797e-12, 2.6953224e-13, -1.4114966e-14, 3.3215425e-16),
    17: (0.0, 1.0362419e-05, -1.4579874e-06, 1.8529048e-07, -8.3025727e-09, -4.080038e-10, 6.0908486e-11, -1.3517154e-12, -8.2786576e-14, 3.4650194e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (431.05813, 1.7, 1.56732),  # 1
    (24.69861, 4.91, None),
    (64.33407, 1.5, 1.48749),
    (29.22841, 2.82, None),
    (32.08779, 4.41, 1.83481),  # 5
    (73.66471, 7.66, None),
    (27.22487, 6.73, 1.6516),
    (-105.36487, 2.98, None),
    (-110.28451, 8.1, 1.497),
    (-15.506, 1.01, 1.51742),  # 10
    (-153.291, 4.61, None),
    (0.0, 9.33, None),
    (-14.55619, 1.1, 1.69895),
    (196.08, 5.68, 1.497),
    (-26.0961, 0.15, None),  # 15
    (146.07815, 8.32, 1.854),
    (-30.01494, 2.73, None),
    (-49.00536, 3.02, 1.85026),
    (-35.931, 1.51, 1.58144),
    (-431.11403, 25.0, None),  # 20
    (0.0, 3.2, 1.5168),
    (0.0, 3.722, None),  # 22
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
