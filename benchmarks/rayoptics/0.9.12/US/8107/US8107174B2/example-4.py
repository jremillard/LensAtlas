"""US8107174B2/example-4: camera lens, 7 elements, 24.401 mm, f/3.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 24.401 / 3.62

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    4: (-0.1911, -3.2349e-05, 7.0644e-08, -1.2501e-07, 3.4516e-09, -6.0254e-11),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.0478, 1.0, (1.755, 52.29)),  # 1
    (7.9274, 3.0, None),
    (10.0991, 1.0, (1.58913, 61.18)),
    (6.8029, 4.0, None),
    (32.0272, 3.0, (1.71736, 29.52)),  # 5
    (-43.9577, 1.0, None),
    (32.6637, 5.0, (1.48749, 70.45)),
    (-11.6735, 0.5, None),
    (0.0, 1.5, None),  # 9: stop
    (-17.5914, 1.5, (1.90366, 31.27)),  # 10
    (26.5782, 1.0, None),
    (-56.3638, 2.5, (1.59319, 67.87)),
    (-12.4855, 0.1, None),
    (-31.8451, 2.0, (1.603, 65.47)),
    (-14.5224, 37.978, None),  # 15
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
