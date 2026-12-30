"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 843.0473  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.415551, -1.88229e-07, 4.77615e-11, -2.42754e-14, 1.71915e-18),
    2: (0.0, 6.49126e-08, 3.13528e-11, -1.23574e-14, 8.4526e-19),
    5: (-3.08905, -4.68538e-06, 1.43842e-09, -6.47043e-13, 1.64181e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (86.679, 17.8, 1.494),  # 1
    (-3300.094, 56.57, None),
    (164.967, 13.46, 1.662),
    (-199.638, 53.5, None),
    (-52.085, 3.47, 1.494),  # 5
    (0.0, 6.85, 1.4),
    (0.0, 9.81, 1.507),
    (-2040.0, 0.0, None),  # 8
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
