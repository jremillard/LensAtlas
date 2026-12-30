"""Camera lens, 9 elements, 9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.28, 0.000301, -4.2e-05, 1e-06, -1.11e-08, 4.55e-11),
    2: (-0.253, -0.00176, -7e-06, 1e-06, -2.97e-08, 2.52e-10),
    3: (0.0, 0.000554, -2.5e-05, 0.0, 0.0, 0.0),
    4: (0.0, 0.00083, -4.8e-05, 0.0, 0.0, 0.0),
    8: (0.0, -0.00018, 3e-06, 0.0, 0.0, 0.0),
    9: (0.0, -0.000133, 7e-06, 0.0, 0.0, 0.0),
    12: (0.0, -0.000457, 1e-06, 0.0, 0.0, 0.0),
    13: (0.0, 0.000303, 2e-06, 0.0, 0.0, 0.0),
    17: (0.0, -0.000134, 3.7e-05, -2e-06, 7.62e-08, -9.25e-10),
    18: (0.0, -0.00385, 0.000242, -9e-06, 2.16e-07, -2.15e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.329, 3.528, 1.689),  # 1
    (6.892, 0.956, None),
    (19.754, 2.204, 1.639),
    (7.769, 2.107, None),
    (-9.319, 4.461, 1.788),  # 5
    (-9.577, 4.08, None),
    (0.0, 0.2, None),
    (8.656, 1.411, 1.537),
    (-74.186, 2.078, None),
    (14.931, 2.2, 1.528),  # 10
    (-9.464, 0.203, None),
    (-11.375, 1.296, 1.537),
    (8.543, 0.553, None),
    (8.439, 3.758, 1.595),
    (-6.746, 1.0, 1.762),  # 15
    (11.981, 0.2, None),
    (11.562, 2.978, 1.693),
    (-89.37, 1.2, None),
    (0.0, 0.58, 1.517),
    (0.0, 0.15, None),  # 20
    (0.0, 0.5, 1.517),
    (0.0, 0.54, None),  # 22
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
