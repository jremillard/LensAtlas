"""Camera lens, 6 elements, 0.848 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.042  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 0.06537, -0.01567, 0.002719, -0.0003299, 2.596e-05, -1.162e-06, 2.26e-08),
    4: (0.0, 0.07252, 0.0377, -0.02743, 0.01128, -0.006205, 0.001781, -0.0001916),
    5: (0.0, 0.001813, 0.01419, -0.0142, 0.007335, -0.002148, 0.0002421, 0.0),
    6: (0.0, 0.03035, -0.01002, 0.002241, -0.0002291, 0.0, 0.0, 0.0),
    8: (0.0, 0.06968, -0.02332, 0.03728, -0.04086, 0.01888, 0.0, 0.0),
    9: (0.0, -0.3639, 0.07845, 0.2108, -0.1131, 0.0, 0.0, 0.0),
    10: (0.0, -0.01952, 0.02232, -0.007608, 0.001226, 0.0, 0.0, 0.0),
    11: (0.0, 0.000592, -0.003108, 0.001035, -0.000104, 0.0, 0.0, 0.0),
    12: (0.0, 0.04346, 0.0144, -0.00335, 0.0002809, 5.849e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.569, 0.63, 1.91),  # 1
    (3.916, 2.564, None),
    (-3.739, 1.063, 1.54),
    (1.855, 1.436, None),
    (9.461, 2.344, 1.64),  # 5
    (-2.735, 0.73, None),
    (0.0, 0.1, None),
    (6.075, 1.514, 1.54),
    (-1.173, 0.464, 1.64),
    (11.304, 0.1, None),  # 10
    (2.834, 1.595, 1.54),
    (-2.058, 0.1, None),
    (0.0, 0.21, 1.52),
    (0.0, 1.205, None),
    (0.0, 0.4, 1.52),  # 15
    (0.0, 0.045, None),  # 16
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
