"""US20140204265A1/embodiment-4: camera lens, 7 elements, 20.42 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 20.42 / 2.89

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -3.8544e-05, -9.2082e-07, 8.5792e-09, -4.6597e-11),
    7: (-0.6857, -0.00053036, 2.5638e-05, 9.0164e-08, -2.5389e-08),
    8: (0.0, -0.00068401, 4.1185e-05, -8.6459e-07, 6.1843e-09),
    11: (-0.9098, -0.00021495, 1.8334e-06, 2.0282e-09, -6.7158e-11),
    12: (0.0, 3.4624e-05, -1.7483e-06, 3.5493e-08, -1.8422e-10),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100, 0.7, (1.567, 42.84)),  # 1
    (12.91, 0.08, (1.534, 41.71)),
    (11.31, 0.9, None),
    (12.47, 1.62, (1.804, 46.5)),
    (249.73, 1.44, None),  # 5
    (0.0, 4.05, None),  # 6: stop
    (-6.02, 0.75, (1.689, 31.16)),
    (-15.92, 0.3, None),
    (-29.58, 3.5, (1.729, 54.67)),
    (-10.66, 0.2, None),  # 10
    (22.1, 3.75, (1.821, 42.71)),
    (-22.8, 1.2, None),
    (-50.87, 0.85, (1.847, 23.78)),
    (35.79, 17.59, None),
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
