"""Infrared lens, 4 elements, 5.152 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.041677, -0.0044462, 0.00036939, -0.00027547, -0.0007093, 0.00040972),
    3: (-11.787, 0.017241, -0.012258, 0.0014958, 0.0064545, -0.0036931),
    5: (-73.391, -0.014376, -0.054798, 0.0098825, 0.036441, -0.021053),
    6: (-13.302, -0.027514, -0.012222, 0.013654, -0.0079882, 0.014253),
    7: (-16.471, -0.081916, 0.0022476, -0.019998, 0.0093137, -0.0089328),
    8: (-0.8331, 0.07377, -0.033017, 0.011462, -0.0019769, 4.5253e-06),
    9: (-14.832, -0.017799, 0.0057906, 0.00039734, -0.00032079, 3.1683e-05),
    10: (4.638, -0.050973, 0.0087924, -0.00174, 0.00017056, -7.3552e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.629, 0.94, 1.5364),
    (3.798, 0.212, None),
    (0.0, 0.202, None),
    (5.467, 0.397, 1.6291),  # 5
    (4.624, 0.739, None),
    (-3.342, 0.673, 1.6291),
    (-1.682, 0.423, None),
    (-2.547, 0.398, 1.5364),
    (6.097, 1.04, None),  # 10
    (0.0, 0.3, 1.51),
    (0.0, 0.075, None),  # 12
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
