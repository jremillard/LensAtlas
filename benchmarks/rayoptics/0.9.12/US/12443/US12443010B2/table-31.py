"""Camera lens, 7 elements, 2.2959 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-6.3, -0.0082994, 0.00086621, -9.7719e-05, 6.9255e-06, -1.5023e-07),
    6: (180.0, -0.00044028, 2.1103e-05, 7.4236e-06, -5.2422e-07, 4.8998e-08),
    7: (-0.6592, 5.864e-05, 0.00012611, 8.3465e-06, -9.7213e-07, 3.697e-10),
    8: (-150.0, 0.0014356, 0.00045836, -2.0429e-05, 1.9197e-06, 9.9586e-07),
    13: (-5.22, -0.0019882, 0.00011805, 3.0623e-05, -4.3412e-06, 2.598e-07),
    14: (-0.1607, 0.0011039, -9.538e-05, 3.5686e-05, -3.7931e-06, 1.6879e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.4, 1.1, 1.77),  # 1
    (5.8127, 3.3023, None),
    (19.78, 0.91, 1.69),
    (3.5797, 3.5856, None),
    (-4.2688, 2.42, 1.59),  # 5
    (-70.0, 0.1791, None),
    (4.1875, 3.45, 1.74),
    (-22.593, 0.0181, None),
    (0.0, 0.3509, None),
    (4.3731, 3.47, 1.5),  # 10
    (-2.89, 0.71, 1.77),
    (8.7, 0.4652, None),
    (7.5602, 3.372, 1.59),
    (-4.7302, 0.1481, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 2.596165, None),  # 16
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
