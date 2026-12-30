"""Projection television lens with plastic aspheres, 13.1 mm F/3, embodiment 10. RayOptics 0.9.12.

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
    1: (99.89908, 1.928159e-05, -2.423915e-08, 2.869503e-11, -1.222559e-14, -2.652584e-19, 3.001476e-21),
    2: (-79.41187, 1.687649e-05, -2.943213e-08, 4.16205e-11, -2.641613e-14, 9.629678e-19, 3.470043e-21),
    17: (-32.94878, 2.168022e-05, -8.96807e-08, -1.661546e-10, 4.029354e-13, -3.612867e-17, 2.230396e-19),
    18: (99.95861, 2.640798e-05, -6.685668e-08, -1.659298e-10, 4.341009e-13, -3.596126e-17, -2.461449e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2317.91, 4.061196, 1.489992),  # 1
    (-7685.313, 0.7536351, None),
    (72.50679, 1.298605, 1.6968),
    (22.72697, 11.74987, None),
    (-252.8271, 11.66906, 1.61293),  # 5
    (577.1316, 2.551327, None),
    (59.3177, 1.299789, 1.63854),
    (27.64018, 36.12846, None),
    (42.35997, 13.00024, 1.69895),
    (-117.676, 1.640229, None),  # 10
    (0.0, 20.71258, None),
    (-28.87555, 2.810199, 1.78472),
    (25.23108, 7.411813, 1.6968),
    (-61.88349, 2.11826, None),
    (36.03857, 11.61748, 1.63854),  # 15
    (-50.65724, 0.2496512, None),
    (72.67479, 1.303835, 1.489992),
    (384.2801, 5.0, None),
    (0.0, 32.5, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.75, 1.471693),
    (0.0, 1.791905, None),  # 22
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
