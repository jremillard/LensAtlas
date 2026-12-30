"""Camera lens, 6 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -8.0812e-07, 4.1922e-11, 4.9406e-13, -4.8023e-16, 7.7604e-20),
    11: (0.0, 1.7571e-06, -1.6052e-09, 1.5277e-11, -2.2836e-14, 2.2169e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (43.479, 12.56, 1.7425),  # 1
    (127.449, 4.53, None),
    (-150.004, 4.82, 1.76182),
    (108.51, 6.43, None),
    (225.705, 4.43, 1.4914),  # 5
    (303.611, 3.0, None),
    (87.434, 9.07, 1.6405),
    (-138.442, 12.59, None),
    (1006.339, 6.04, 1.67003),
    (-98.621, 10.07, None),  # 10
    (-29.026, 4.53, 1.4914),
    (-222.004, 34.80801, None),  # 12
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
