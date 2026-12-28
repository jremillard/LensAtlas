"""US20100149663A1/embodiment-1: camera lens, 5 elements, 30.76 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 30.76 / 2.07

ASPHERES = {  # surface: conic constant, A4, A6
    4: (0.02, 1.10721e-05, 1.837e-07),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.875, 3.34, (1.6968, 55.5)),  # 1
    (35.4, 0.29, None),
    (13.83, 1.85, (1.68384, 31.6)),
    (8.946, 4.25, None),
    (0.0, 5.4, None),  # 5: stop
    (-8.3, 0.65, (1.78472, 25.7)),
    (-53.59, 0.22, None),
    (-37.47, 3.62, (1.8042, 46.5)),
    (-11.763, 0.12, None),
    (206.3, 3.5, (1.883, 40.8)),  # 10
    (-26.52, 21.35, None),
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
