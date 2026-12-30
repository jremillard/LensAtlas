"""Wafer lens of six parts, 1.902 mm f/2.4, 72 degrees, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.9365, 0.1608, 0.9143, -5.9352, 30.9975, -62.9746, 0.0),
    6: (-2.8798, 0.2217, -0.885, 13.0059, -59.8018, 99.1694, 0.0),
    7: (-71.4806, -1.8068, 12.245, -74.01, 274.4615, -480.428, 196.6328),
    11: (-3.8944, -0.7278, 0.9183, -1.134, 6.4505, -6.6272, 0.0),
    12: (0.0, -0.3916, -0.6202, 2.634, -2.6121, 0.7947, 0.0),
    16: (-6.5687, -0.3579, 0.3852, -0.3852, 0.2154, -0.0521, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.873, 0.212, 1.511),  # 1
    (0.0, 0.0, None),
    (0.0, 0.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.02, 1.595),  # 5
    (4.531, 0.25, None),
    (-1.793, 0.02, 1.595),
    (0.0, 0.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.35, 1.52),  # 10
    (-0.49, 0.03, None),
    (-15.0, 0.02, 1.52),
    (0.0, 0.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.02, 1.52),  # 15
    (0.586, 0.383, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.04, None),  # 18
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
out["ttl"] = None  # this program cannot calculate it
print(json.dumps(out))
