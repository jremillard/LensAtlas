"""Camera lens, 3 elements, 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.33, -0.0001, -4e-05),
    3: (-8.07, 0.002, -6e-05),
    4: (-33.071, 0.003, -0.0002),
    5: (2.896, 0.004, -0.0002),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (4.762, 2.0, 1.537),
    (-12.024, 0.1, None),
    (-13.438, 0.898, 1.62),
    (6.244, 0.1, None),  # 5
    (4.317, 1.145, 2.119),
    (4.014, 1.0, None),
    (0.0, 2.5, 1.519),
    (0.0, 9.5, 1.519),
    (0.0, 3.0, 1.519),  # 10
    (0.0, 0.5, None),
    (0.0, 0.21, 1.519),
    (0.0, 0.1, None),  # 13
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
