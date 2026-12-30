"""Projection television lens with plastic aspheres, 13.09 mm F/3, embodiment 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.65  # no value depends on it
DISTANCE = 635.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (100.0001, 3.248251e-05, -6.08689e-08, 8.837601e-11, -5.15408e-14, -1.035071e-17, 3.153386e-20),
    2: (44.0595, 2.743487e-05, -6.547972e-08, 9.606841e-11, -6.205737e-14, 6.565884e-18, 5.537783e-21),
    17: (-65.98609, 1.411972e-05, -1.725094e-07, -2.775721e-10, 1.083998e-12, -3.542026e-15, 1.19586e-17),
    18: (-41.30937, 3.367615e-05, -9.468725e-08, -4.292242e-10, 1.30916e-12, -9.331098e-16, 7.748371e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-599.2092, 2.676792, 1.489992),  # 1
    (1391.308, 1.257861, None),
    (66.66451, 2.647799, 1.816),
    (21.26742, 19.55055, None),
    (-35.03642, 13.00301, 1.78446),  # 5
    (-47.82944, 0.6216297, None),
    (41.01784, 2.029422, 1.743065),
    (30.87222, 17.37111, None),
    (37.60808, 5.001567, 1.74077),
    (-1593.841, 11.22675, None),  # 10
    (0.0, 14.70783, None),
    (-24.7878, 1.500387, 1.80518),
    (26.28332, 4.117082, 1.787854),
    (-56.46642, 0.3882194, None),
    (34.20678, 12.38591, 1.755),  # 15
    (-40.88545, 0.5457473, None),
    (86.75544, 1.495717, 1.489992),
    (186.7659, 5.0, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.598574, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
