"""US7995293B2/example-7: four-element wafer-level lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import Conic, EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.932, 0.35, (1.514, 56.5)),
    (0.0, 0.4, (1.52, 62.0)),  # 2: stop
    (0.0, 0.07, (1.514, 56.5)),
    (3.829, 0.27, None),
    (-6.783, 0.21, (1.571, 34.9)),
    (0.0, 1.1, (1.52, 62.0)),
    (0.0, 0.3, (1.571, 34.9)),
    (5.538, 0.1, None),
    (0.0, 0.5, (1.507, 63.4)),
    (0.0, -0.050033, None),
]

CONICS = {1: -0.59157, 4: -1.0621}  # K; all their polynomial terms are zero
ASPHERES = {  # K, then A4 to A14
    5: (-26.623, -2.0813e-01, 5.0024, -4.3352e+01, 2.1352e+02, -5.5557e+02, 5.9112e+02),
    8: (6.2791, 3.5505e-01, -6.8457, 5.4226e+01, -1.5241e+02, -1.151836049e+02, 8.600178172e+02),
}


def first_order(table):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    # No F-number is given; F/4 only sets the pupil.
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=2.54 / 4)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 2:
            sm.set_stop()
        if number in CONICS:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=CONICS[number])
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


# Without the plate after surface 8, the paraxial focus is the back focus in air.
print(json.dumps({"f": first_order(ROWS).efl, "bf": first_order(ROWS[:8]).bfl}))
