"""US7920327B2/table-2: camera lens, 7 elements, 5.52 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 5.52 / 2.81

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -0.0005032116, -1.566169e-06, -6.296946e-08, -4.131763e-09),
    7: (0.0, -0.0005642369, 2.840627e-05, -6.556837e-06, 6.224282e-07),
    8: (0.0, 0.0003884155, 3.594826e-05, -6.570794e-06, 7.852812e-07),
    13: (0.0, 0.0008177874, -0.0001724223, 9.685148e-06, -2.412672e-07),
    14: (0.0, 0.001718332, -0.0002303302, 1.18136e-05, -2.591639e-07),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (218.5859, 0.7, (1.883, 40.8)),  # 1
    (8.2896, 0.2, (1.5342, 41.7)),
    (6.6458, 2.1, None),
    (12.4028, 1.8, (1.92286, 20.9)),
    (34.087, 18.85, None),  # 5
    (0.0, 0.0, None),  # 6: stop
    (5.3761, 1.632, (1.6935, 53.3)),
    (-50.4856, 0.1, None),
    (10.6666, 1.421, (1.83481, 42.7)),
    (-15.4769, 0.403, (1.72825, 28.3)),  # 10
    (3.669, 0.0, None),
    (0.0, 5.056, None),
    (27.0918, 1.894, (1.5247, 56.2)),
    (-12.3513, 2.635, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 15
    (0.0, 1.0, None),
    (0.0, 0.5, (1.618, 63.4)),
    (0.0, 0.6, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
