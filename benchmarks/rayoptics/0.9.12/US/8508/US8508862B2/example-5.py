"""Camera lens, 4 elements, 4.45 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    8: (1.649144471, -0.004652144836, 0.009895083359, -0.02276779822, 0.009953513298, 0.008074522583, -0.01171582453, 0.005106903139, -0.0008141031646),
    9: (18.83468751, -0.001919688115, 0.003321459082, 0.01305029618, -0.0168946153, 0.008162432445, -0.0001049080871, -0.001050520151, 0.000218955607),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-19.8809, 0.9, 1.48749),  # 1
    (4.0158, 4.939, None),
    (0.0, 0.202, None),
    (4.5092, 2.914, 1.883),
    (-26.1775, 0.567, None),  # 5
    (-8.7832, 0.7, 1.92286),
    (5.9625, 0.204, None),
    (4.0404, 2.0, 1.80348),
    (-16.464, 4.193, None),
    (0.0, 0.4, 1.5168),  # 10
    (0.0, 0.5, None),  # 11
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
