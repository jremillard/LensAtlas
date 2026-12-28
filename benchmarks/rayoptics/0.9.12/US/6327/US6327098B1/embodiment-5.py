"""US6327098B1/embodiment-5: zoom lens, 11 elements, 20.6 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 20.6 / 4

ASPHERES = {  # surface: conic constant, A4, A6, A8
    5: (-1.0, -9.67e-06, -1.87e-08, -8.47e-11),
    20: (0.0, 2.53e-06, -6.23e-09, -2.97e-10),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.9, 1.5, (1.7725, 49.6)),  # 1
    (17.929, 7.3, None),
    (71.7, 1.5, (1.804, 46.6)),
    (24.6, 0.28, (1.53256, 45.9)),
    (19.581, 8.93, None),  # 5
    (37.35, 3.05, (1.84666, 23.8)),
    (84.318, 14.651, None),
    (56.405, 5.0, (1.51742, 52.4)),
    (-23.707, 1.5, (1.804, 46.6)),
    (-59.155, 8.485, None),  # 10
    (0.0, 1.7, None),  # 11: stop
    (0.0, 2.73, (1.61772, 49.8)),
    (-33.209, 0.1, None),
    (24.406, 5.4, (1.48749, 70.2)),
    (-24.406, 1.5, (1.8061, 40.9)),  # 15
    (135, 8.38, None),
    (46.238, 2.08, (1.84666, 23.8)),
    (21.5, 1.73, None),
    (-139, 3.0, (1.58913, 61.2)),
    (-22.003, 36.91, None),  # 20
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
