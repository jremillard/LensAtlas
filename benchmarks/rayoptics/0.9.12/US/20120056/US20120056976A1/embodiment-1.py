"""US20120056976A1/embodiment-1: camera lens, 6 elements, 20.263 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 20.263 / 2.86

ASPHERES = {  # surface: conic constant, A4, A6, A8
    11: (-1.0, 3.28982e-05, 9.45759e-08, 5.80525e-09),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.28, 1.3, (1.7433, 49.2)),  # 1
    (7.819, 3.82, None),
    (-22.5, 0.8, (1.51823, 59)),
    (16.2, 2.67, (1.883, 40.8)),
    (-49.03, 2.39, None),  # 5
    (0.0, 4.05, None),  # 6: stop
    (24.1, 4.4, (1.8042, 46.5)),
    (-9.6, 1.0, (1.69895, 30.1)),
    (25.17, 1.74, None),
    (-105, 2.74, (1.68997, 53)),  # 10
    (-16.4, 22.539, None),
    (0.0, 1.12, (1.5168, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.7, (1.5168, 64.2)),
    (0.0, 0.46, None),  # 15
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
