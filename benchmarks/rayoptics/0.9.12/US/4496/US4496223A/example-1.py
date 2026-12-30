"""Camera lens with a long-focus front part, 3 elements, 137 mm f/12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 7.19e-06, -6.08e-09, 7.81e-15, 5.02e-21, 0.0),
    3: (0.0, -3.55e-06, -5.06e-09, -1.11e-13, -8.85e-20, 0.0),
    6: (0.0, 4.72e-06, 1.3e-08, -7.29e-10, 6.39e-12, -2.13e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.59, 8.76, 1.4917),  # 1
    (88.41, 6.72, None),
    (61.39, 1.03, 1.592),
    (15.45, 4.12, None),
    (18.8, 3.16, 1.4917),  # 5
    (28.23, 101.8948, None),  # 6
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_rear"] = focal_length(build(ROWS[4:6], first=5))
print(json.dumps(out))
