"""US5589988A/table-1: camera lens, 8 elements, 35.7 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 35.7 / 1.4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    12: (0.3693900000000001, -1.098501e-05, 1.722887e-08, -6.410003e-11, 1.343541e-13),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (132.725, 2.0, (1.744, 45.06)),  # 1
    (32.475, 10.3, None),
    (-115.404, 16.0, (1.51823, 58.96)),
    (40.129, 8.0, (1.84042, 43.34)),
    (-107.748, 7.2, None),  # 5
    (39.726, 9.0, (1.84042, 43.34)),
    (-104.146, 3.44, (1.7552, 27.64)),
    (71.207, 5.03, None),
    (0.0, 8.3, None),  # 9: stop
    (-30.361, 1.56, (1.86074, 23)),  # 10
    (142.08, 1.3, None),
    (351.791, 10.73, (1.80411, 46.43)),
    (-39.085, 0.23, None),
    (-805.824, 4.8, (1.7481, 52.06)),
    (-41.086, 38.0, None),  # 15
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
