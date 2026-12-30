"""Camera lens, 4 elements, 4.3 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    2: (-11.2, 0.0, 0.196, 0.0, -0.235, 0.0, 0.19, 0.0, -0.082, 0.0),
    3: (9.49, 0.0, 0.032, 0.0, -0.0895, 0.0, 0.097, 0.0, -0.04, 0.0),
    4: (0.0, 0.0115, 0.031, -0.00119, -0.0366, -0.0151, 0.0719, 0.0258, -0.0357, 0.0),
    5: (1.36, -0.000429, 0.0371, 0.0149, -0.00942, -0.00609, 0.0125, -0.0162, 0.029, 0.0),
    6: (5.53, -0.0226, 0.0946, -0.119, 0.00154, 0.00345, 0.0269, 0.00296, -0.0169, 0.0),
    7: (-7.23, -0.162, 0.00348, 0.099, -0.0937, 0.0216, -0.00378, 0.0094, 0.00217, -0.00304),
    8: (-8.33, -0.198, -0.12, 0.0913, 0.00599, 0.00343, -0.0028, -0.00148, -7.9e-05, 0.000204),
    9: (-4.52, -0.0433, -0.132, 0.114, -0.0278, -0.00334, 0.00085, 0.000644, -0.000151, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.154, None),  # 1
    (1.855, 0.723, 1.535),
    (-6.475, 0.038, None),
    (-50.724, 0.597, 1.64),
    (3.319, 0.806, None),  # 5
    (-4.834, 0.918, 1.535),
    (-1.566, 0.176, None),
    (3.354, 0.63, 1.535),
    (0.986, 0.362, None),
    (0.0, 0.1, 1.518),  # 10
    (0.0, 0.65, None),  # 11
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
print(json.dumps(out))
