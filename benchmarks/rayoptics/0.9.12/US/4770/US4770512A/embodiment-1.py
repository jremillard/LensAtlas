"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -7.9764e-07, -9.3688e-11, -7.8646e-16, -3.2028e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (212.7228, 10.7345, 1.58921),  # 1
    (90.7741, 52.701, None),
    (984.8515, 18.6507, 1.58913),
    (-484.2667, 0.3661, None),
    (196.7089, 18.347, 1.80518),  # 5
    (-5584.2503, 11.1192, 1.58921),
    (72.3487, 34.6362, None),
    (105.89, 28.8438, 1.713),
    (-161.2411, 0.598, None),
    (-1131.6585, 5.0159, 1.58921),  # 10
    (153.2492, 12.0409, None),
    (0.0, 15.4852, None),
    (-151.8295, 8.1081, 1.51742),
    (0.0, 14.3342, None),
    (-101.5101, 5.2589, 1.84666),  # 15
    (250.1086, 26.7816, 1.816),
    (-82.7431, 0.3581, None),
    (921.0977, 14.2882, 1.816),
    (-184.3846, 132.142929, None),  # 19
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
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
