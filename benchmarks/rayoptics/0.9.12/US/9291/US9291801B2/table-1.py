"""Wide-angle lens, 5 elements, 2.87 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.006713, 0.000151),
    2: (0.0, 0.01667, 0.0004431),
    3: (0.0, 0.03703, -0.003694),
    4: (0.0, 0.01016, -0.008772),
    5: (0.0, -0.006026, 0.000557),
    6: (0.0, 0.008672, -0.0008222),
    8: (0.0, 0.01542, -0.003746),
    9: (0.0, 0.03297, -0.004211),
    10: (0.0, 0.06873, 0.007125),
    11: (0.0, 0.03874, 0.01252),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.927, 0.6, 1.535),  # 1
    (-372.607, 0.496, None),
    (96.016, 0.6, 1.535),
    (1.854, 1.979, None),
    (-6.174, 1.293, 1.535),  # 5
    (-2.498, 0.84, None),
    (0.0, 0.346, None),
    (2.512, 1.442, 1.535),
    (-1.879, 0.1, None),
    (-1.553, 0.348, 1.614),  # 10
    (-5.309, 0.7, None),
    (0.0, 0.7, 1.517),
    (0.0, 1.523, None),  # 13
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
