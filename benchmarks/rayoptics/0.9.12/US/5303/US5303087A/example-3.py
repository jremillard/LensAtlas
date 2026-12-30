"""Camera lens, 7 elements, 92.7 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.445e-06, 2.324e-09, -3.611e-12, 2.252e-15),
    5: (0.0, 5.658e-06, 2.678e-09, -5.922e-12, 2.697e-15),
    6: (0.0, -2.923e-07, 7.218e-09, -1.465e-11, -2.667e-14),
    7: (0.0, 4.681e-07, 6.221e-09, -1.444e-11, -1.708e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.15, 5.37, 1.79191),  # 1
    (119.83, 4.0, 1.69979),
    (34.72, 9.88, None),
    (134.42, 4.0, 1.49375),
    (145.3, 57.75, None),  # 5
    (1913.49, 3.0, 1.49375),
    (-664.75, 35.46, None),
    (-85.98, 5.0, 1.81265),
    (-1914.43, 0.61, None),
    (-419.57, 5.84, 1.69979),  # 10
    (-62.3, 0.2, None),
    (-7065.46, 5.41, 1.69979),
    (-91.27, 182.130883, None),  # 13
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
