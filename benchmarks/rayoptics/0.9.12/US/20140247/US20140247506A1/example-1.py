"""US20140247506A1/example-1: camera lens, 10 elements, 61.06 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 61.06 / 2.48

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10
    12: (-31.54014, -0.000188631, 0.0002861281, -7.19871e-05, 1.134194e-05, -2.726246e-07, -1.992572e-07, 2.806654e-08, -1.18193e-09),
    13: (60.1, -0.0001680437, 0.0001554805, -5.548409e-05, 1.067906e-05, -1.051099e-06, 4.143267e-08, 3.478004e-10, -4.029777e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.9744, 3.17, (1.48749, 70.2)),  # 1
    (0.0, 0.1, None),
    (28.9998, 3.8, (1.58913, 61.1)),
    (52.7228, 0.1, None),
    (18.5122, 5.5, (1.72916, 54.7)),  # 5
    (57.135, 1.16, (1.6668, 31.1)),
    (12.7943, 4.2, None),
    (0.0, 2.6, None),  # 8: stop
    (-317.3207, 1.01, (1.51742, 48.8)),
    (17.18, 2.8, (1.497, 81.5)),  # 10
    (52.4398, 2.54, None),
    (34.5881, 2.6, (1.80348, 40.4)),
    (106.5522, 1.8, None),
    (0.0, 1.8, (1.72916, 54.7)),
    (22.466, 3.55, None),  # 15
    (28.6691, 2.82, (1.51823, 58.9)),
    (77.4943, 1.81, None),
    (236.5466, 3.0, (1.804, 46.6)),
    (-56.9828, 18.46, None),
    (0.0, 2.85, (1.5168, 64.2)),  # 20
    (0.0, -0.001, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
