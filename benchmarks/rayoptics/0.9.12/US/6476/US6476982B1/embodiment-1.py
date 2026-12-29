"""US6476982B1/embodiment-1: camera lens, 4 elements, 5.7 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # the stop is 0.66 in front of it, no result depends on that
EPD = 5.7 / 2.85

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (-23.8604, -0.0409849, 0.00616592, 0.0, 0.0),
    5: (-7.38406, -0.0381281, 0.00504072, 0.000607261, 6.88523e-05),
    6: (2.25228, -0.0353667, 0.00203259, 6.85038e-05, -3.86813e-05),
    7: (-11.5784, -0.00498743, -0.00264256, 0.000374355, -2.29586e-05),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.663, 1.56, (1.835, 42.98)),  # 1: stop
    (-3.704, 0.81, (1.74077, 27.76)),
    (4.756, 0.64, None),
    (-3.704, 1.21, (1.49241, 57.93)),
    (-2.503, 0.03, None),  # 5
    (4.599, 1.24, (1.49241, 57.93)),
    (3.336, 0.69, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.0, None),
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
