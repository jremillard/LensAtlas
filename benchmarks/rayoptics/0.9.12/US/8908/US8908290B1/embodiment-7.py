"""Wide-angle lens, 6 elements, 2.6 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.6271, -0.092343, 0.136, 0.1963, -4.9418, 13.682, -12.942),
    3: (-4.447, -0.33021, 0.41974, -1.1705, 0.16733, 0.66949, -0.34243),
    4: (-4.1491, -0.2339, 0.7147, -2.044, 1.7301, -0.28978, -1.282),
    5: (-4.6094, -0.10419, -0.014577, 0.85196, -3.091, 3.7382, -1.7168),
    6: (-2.1551, -0.14213, 0.13414, -0.68302, 0.96984, -0.7336, 0.26776),
    7: (2.8856, -0.025864, 0.032334, -0.79934, 2.1894, -2.4146, 0.97022),
    8: (-1.3915, 0.79415, -3.5253, 8.6596, -10.39, 6.0711, -1.3996),
    9: (-1.5771, 0.1872, -1.099, 2.32, -2.0549, 0.84844, -0.13526),
    10: (-3.9883, -0.073274, 0.069754, -0.060081, 0.029577, -0.0082079, 0.00088609),
    11: (-5.738, 0.19211, -0.21644, 0.11728, -0.033057, 0.0044423, -0.00021974),
    12: (-2.6746, -0.21681, -0.0027649, 0.051477, -0.01901, 0.0027665, -0.00014641),
    13: (-1.0665, -0.4106, 0.18692, -0.053792, 0.0096061, -0.00097356, 4.2255e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.058, None),  # 1
    (2.421, 0.252, 1.544),
    (2.254, 0.1, None),
    (1.413, 0.269, 1.544),
    (1.673, 0.127, None),  # 5
    (2.969, 0.65, 1.544),
    (-2.15, 0.328, None),
    (-0.461, 0.26, 1.64),
    (-1.082, 0.05, None),
    (1.34, 0.599, 1.544),  # 10
    (-9.725, 0.05, None),
    (0.872, 0.35, 1.544),
    (0.865, 0.6, None),
    (0.0, 0.25, 1.517),
    (0.0, 0.454, None),  # 15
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
