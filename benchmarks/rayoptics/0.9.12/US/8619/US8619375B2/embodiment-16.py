"""Miniature camera lens, 4 elements, 2.823 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.8184, 0.011146, 0.15533, -0.79384, 0.45016, 0.84317, 0.8532, -3.1326),
    2: (-10.378, -0.088632, -0.30322, 0.31697, -0.14871, -0.34681, -0.36506, 0.9719),
    3: (747.74, -0.072129, -0.16932, 0.023313, 0.56897, -0.6435, -0.2406, 0.62937),
    4: (4.6432, 0.042166, -0.16127, 0.10253, 0.071736, -0.04292, 0.051079, -0.14106),
    5: (-8.8339, 0.040968, -0.054706, 0.035823, -0.066339, 0.021539, 0.057504, -0.05571),
    6: (-3.7012, -0.11957, 0.10153, -0.0064485, -0.0030621, 0.0028512, 0.00065568, -0.00075603),
    7: (12.903, -0.16412, 0.058105, 0.0067739, -0.0076926, 0.0013565, -3.1187e-05, -1.2656e-05),
    8: (-5.842, -0.12132, 0.05402, -0.018315, 0.0039258, -0.00037036, -1.1882e-05, 2.6099e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.569, 0.574, 1.544),  # 1
    (-6.639, 0.038, None),
    (32.148, 0.3, 1.6142),
    (2.446, 0.467, None),
    (-3.267, 0.61, 1.544),  # 5
    (-0.853, 0.154, None),
    (6.879, 0.445, 1.544),
    (0.969, 0.5, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.447, None),  # 10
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
