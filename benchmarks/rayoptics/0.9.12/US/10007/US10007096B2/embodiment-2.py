"""Infrared lens, 3 elements, 1.264 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.063  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.14591, -0.14983, 1.4038, -29.628, 229.43, -806.46, 1012.2),
    4: (8645.3, -0.25141, 4.8007, -69.229, 454.91, -1354.1, 1433.0),
    5: (-0.50418, 2.165, -3.7831, -34.353, 494.18, -1670.0, 1843.3),
    6: (-1.4998, -0.32878, 3.5347, -30.133, 146.09, -261.2, 144.85),
    7: (-10.282, 1.8526, -13.143, 58.273, -167.68, 261.12, -179.38),
    8: (-5.4983, -0.08368, 1.1134, -6.4602, 13.145, -20.481, 15.542),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.003, None),  # 1
    (0.0, -0.003, None),
    (0.956, 0.479, 1.535),
    (-56.134, 0.258, None),
    (-0.453, 0.221, 1.6272),  # 5
    (-0.499, 0.03, None),
    (0.669, 0.274, 1.6272),
    (0.752, 0.367, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.144, None),  # 10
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
