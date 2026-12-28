"""US5589988A/table-4: camera lens, 10 elements, 28.6 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 28.6 / 1.4

ASPHERES = {  # surface: conic constant, A4, A6, A8
    15: (-0.20537000000000005, -8.365531e-06, 0.0, 7.9568e-12),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (103.917, 2.0, (1.84042, 43.3)),  # 1
    (33.072, 7.8, None),
    (96.036, 2.0, (1.84042, 43.34)),
    (43.058, 7.3, None),
    (-350.144, 9.31, (1.5168, 64.12)),  # 5
    (39.746, 20.0, (1.84042, 43.34)),
    (-71.04, 7.0, None),
    (36.861, 7.5, (1.80218, 44.69)),
    (-482.972, 2.0, (1.79504, 28.56)),
    (53.29, 9.68, None),  # 10
    (0.0, 8.42, None),  # 11: stop
    (-25.253, 2.0, (1.86074, 23)),
    (550, 6.3, (1.84042, 43.3)),
    (-67.714, 0.6, None),
    (-7898.92, 4.5, (1.77279, 49.44)),  # 15
    (-36.533, 0.2, None),
    (-108.899, 4.5, (1.7481, 52.06)),
    (-41.522, 38.0, None),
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
