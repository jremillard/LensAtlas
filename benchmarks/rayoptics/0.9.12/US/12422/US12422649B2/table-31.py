"""Camera lens, 5 elements, 13.972 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.69  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.1417, 0.00022659, 8.1071e-06, 5.7623e-08, 1.4335e-09, 3.1912e-11),
    2: (0.4248, 0.00015838, 5.3593e-06, -4.6926e-08, 3.5064e-09, -6.482e-11),
    9: (16.9736, -0.00029068, -9.2706e-06, -6.8221e-07, 3.812e-08, -1.7576e-09),
    10: (42.919, -0.00015483, -1.5656e-05, -3.0863e-07, 1.1839e-08, -1.2314e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.4041, 2.0, 1.59),  # 1
    (-11.3007, -0.4026, None),
    (0.0, 5.9546, None),
    (28.142, 3.33, 1.62),
    (-17.458, 0.1, None),  # 5
    (9.97, 3.61, 1.62),
    (-23.39, 2.5, 1.67),
    (7.0, 2.6432, None),
    (19.9963, 4.4, 1.69),
    (31.2574, 1.0, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 1.7744, None),  # 12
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
