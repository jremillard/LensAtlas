"""Near-infrared lens, 4 elements, 5.13 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.26199, 0.000850175, -0.00583519, -0.000336563, 0.00029388, 0.000116937),
    2: (0.0, 0.00370027, 0.00221037, -0.000682355, -0.000165613, 0.000279955),
    3: (35.7167, 0.027925, 0.00675121, -0.00209445, -0.00279056, -0.000335083),
    4: (0.0, -0.000389688, -0.00459775, -0.00636367, -0.00472231, 0.00161195),
    6: (30.2622, -0.06681, -0.0135773, -0.0500447, 0.0540836, -0.0449342),
    7: (-1.64817, 0.0058376, -0.0103933, -0.00016329, -0.00285465, 0.00109718),
    8: (0.0, 0.0807492, -0.0200013, -0.00172325, 0.00112861, 0.000312231),
    9: (0.0, 0.014446, -0.0178127, 0.00102944, 0.000685015, -0.000111849),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.39987, 0.837, 1.5357),  # 1
    (-9.80467, 0.15, None),
    (9.74834, 0.35, 1.5662),
    (5.45457, 0.232, None),
    (0.0, 1.234, None),  # 5
    (-6.30719, 1.001, 1.5357),
    (-4.52671, 0.397, None),
    (-1.82312, 0.35, 1.5357),
    (-7.0, 0.15, None),
    (0.0, 0.21, 1.5098),  # 10
    (0.0, 0.49, None),  # 11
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
