"""Rigid endoscope, objective and five relay lenses, field 100 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.041  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 0.06865, 2.2166e-07, 4.9055e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2208, 1.51633),  # 1
    (0.0, 0.1472, None),
    (0.0, 0.1472, 1.788),
    (0.4823, 0.2208, None),
    (0.0, 0.8254, 1.788),  # 5
    (0.0, 2.9722, 1.788),
    (-2.0219, 0.0736, None),
    (4.7913, 1.3027, 1.63854),
    (-1.2872, 0.5152, 1.84666),
    (-2.338, 0.5648, None),  # 10
    (-4.9163, 0.5152, 1.72825),
    (2.5517, 1.023, 1.7725),
    (-14.3095, 2.9439, None),
    (5.3249, 17.6634, 1.62004),
    (0.0, 1.2438, None),  # 15
    (11.3752, 1.9503, 1.6516),
    (-2.57, 0.9936, 1.8061),
    (-5.7406, 2.0681, None),
    (0.0, 17.6634, 1.62004),
    (-8.3717, 2.9439, None),  # 20
    (8.3717, 17.6634, 1.62004),
    (0.0, 1.2438, None),
    (11.3752, 1.9503, 1.6516),
    (-2.57, 0.9936, 1.8061),
    (-5.7406, 2.0681, None),  # 25
    (0.0, 17.6634, 1.62004),
    (-8.3717, 2.9439, None),
    (8.3717, 17.6634, 1.62004),
    (0.0, 1.2438, None),
    (11.3752, 1.9503, 1.6516),  # 30
    (-2.57, 0.9936, 1.8061),
    (-5.7406, 2.0681, None),
    (0.0, 17.6634, 1.62004),
    (-8.3717, 2.9439, None),
    (8.3717, 17.6634, 1.62004),  # 35
    (0.0, 1.2438, None),
    (11.3752, 1.9503, 1.6516),
    (-2.57, 0.9936, 1.8061),
    (-5.7406, 2.0681, None),
    (0.0, 17.6634, 1.62004),  # 40
    (-8.3717, 2.9439, None),
    (8.3717, 17.6634, 1.62004),
    (0.0, 1.2438, None),
    (11.3752, 1.9503, 1.6516),
    (-2.57, 0.9936, 1.8061),  # 45
    (-5.7406, 2.0681, None),
    (0.0, 15.9559, 1.62004),
    (0.0, 1.5971, 1.51633),
    (-18.5709, 1.435282, None),  # 49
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
