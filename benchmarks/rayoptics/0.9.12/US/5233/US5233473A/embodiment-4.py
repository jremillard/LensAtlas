"""Rigid endoscope, objective and five relay lenses, field 110 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.039  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.028058, -4.1412e-07, -2.3294e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.226, 1.51633),  # 1
    (0.0, 0.1507, None),
    (0.0, 0.1507, 1.788),
    (0.4115, 0.226, None),
    (0.0, 0.3574, 1.788),  # 5
    (0.0, 3.4091, 1.788),
    (-2.0163, 0.0753, None),
    (5.0184, 1.3334, 1.63854),
    (-1.8171, 0.5273, 1.84666),
    (-2.2332, 0.4631, None),  # 10
    (-6.0563, 0.5273, 1.72825),
    (1.0686, 1.0471, 1.7725),
    (3.6977, 3.0132, None),
    (8.5689, 18.0794, 1.62004),
    (0.0, 1.2731, None),  # 15
    (11.6431, 1.9963, 1.6516),
    (-2.6305, 1.017, 1.8061),
    (-5.8758, 2.1168, None),
    (0.0, 18.0794, 1.62004),
    (-8.5689, 3.0132, None),  # 20
    (8.5689, 18.0794, 1.62004),
    (0.0, 1.2731, None),
    (11.6431, 1.9963, 1.6516),
    (-2.6305, 1.017, 1.8061),
    (-5.8758, 2.1168, None),  # 25
    (0.0, 18.0794, 1.62004),
    (-8.5689, 3.0132, None),
    (8.5689, 18.0794, 1.62004),
    (0.0, 1.2731, None),
    (11.6431, 1.9963, 1.6516),  # 30
    (-2.6305, 1.017, 1.8061),
    (-5.8758, 2.1168, None),
    (0.0, 18.0794, 1.62004),
    (-8.5689, 3.0132, None),
    (8.5689, 18.0794, 1.62004),  # 35
    (0.0, 1.2731, None),
    (11.6431, 1.9963, 1.6516),
    (-2.6305, 1.017, 1.8061),
    (-5.8758, 2.1168, None),
    (0.0, 18.0794, 1.62004),  # 40
    (-8.5689, 3.0132, None),
    (8.5689, 18.0794, 1.62004),
    (0.0, 1.2731, None),
    (11.6431, 1.9963, 1.6516),
    (-2.6305, 1.017, 1.8061),  # 45
    (-5.8758, 2.1168, None),
    (0.0, 16.3317, 1.62004),
    (0.0, 1.6346, 1.51633),
    (-19.0082, 1.593451, None),  # 49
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["image_height"] = None  # this program cannot calculate it
out["distortion"] = None  # this program cannot calculate it
print(json.dumps(out))
