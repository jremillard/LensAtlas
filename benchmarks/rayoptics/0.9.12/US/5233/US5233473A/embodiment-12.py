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
    13: (0.0, 0.075715, 1.1253e-07, 2.8302e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2322, 1.51633),  # 1
    (0.0, 0.1548, None),
    (0.0, 0.1548, 1.788),
    (0.7213, 0.2322, None),
    (0.0, 1.6335, 1.788),  # 5
    (0.0, 2.3604, 1.788),
    (-4.1084, 0.0774, None),
    (2.1253, 1.3699, 1.63854),
    (-1.3537, 0.5418, 1.84666),
    (-4.0287, 0.0774, None),  # 10
    (16.5772, 0.5418, 1.72825),
    (6.3663, 1.0758, 1.7725),
    (-5.2788, 3.0959, None),
    (12.6161, 18.5756, 1.62004),
    (0.0, 1.308, None),  # 15
    (11.9627, 2.0511, 1.6516),
    (-2.7027, 1.0449, 1.8061),
    (-6.0371, 2.1749, None),
    (0.0, 18.5756, 1.62004),
    (-8.804, 3.0959, None),  # 20
    (8.804, 18.5756, 1.62004),
    (0.0, 1.308, None),
    (11.9627, 2.0511, 1.6516),
    (-2.7027, 1.0449, 1.8061),
    (-6.0371, 2.1749, None),  # 25
    (0.0, 18.5756, 1.62004),
    (-8.804, 3.0959, None),
    (8.804, 18.5756, 1.62004),
    (0.0, 1.308, None),
    (11.9627, 2.0511, 1.6516),  # 30
    (-2.7027, 1.0449, 1.8061),
    (-6.0371, 2.1749, None),
    (0.0, 18.5756, 1.62004),
    (-8.804, 3.0959, None),
    (8.804, 18.5756, 1.62004),  # 35
    (0.0, 1.308, None),
    (11.9627, 2.0511, 1.6516),
    (-2.7027, 1.0449, 1.8061),
    (-6.0371, 2.1749, None),
    (0.0, 18.5756, 1.62004),  # 40
    (-8.804, 3.0959, None),
    (8.804, 18.5756, 1.62004),
    (0.0, 1.308, None),
    (11.9627, 2.0511, 1.6516),
    (-2.7027, 1.0449, 1.8061),  # 45
    (-6.0371, 2.1749, None),
    (0.0, 16.7799, 1.62004),
    (0.0, 1.6795, 1.51633),
    (-19.5299, 1.698314, None),  # 49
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
