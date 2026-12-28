"""US2627204A/example-2: camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.63214, 0.05996, (1.62139, 60.3)),  # 1
    (1.76011, 0.004, None),
    (0.43828, 0.06395, (1.65953, 57)),
    (1.0868, 0.07195, None),
    (0.97029, 0.04896, (1.64691, 33.9)),  # 5
    (0.27096, 0.09393, None),
    (0.0, 0.09493, None),  # 7: stop
    (-0.26444, 0.02198, (1.63652, 35.5)),
    (0.77003, 0.09693, (1.69347, 53.5)),
    (-0.37233, 0.003, None),  # 10
    (3.76623, 0.07794, (1.72381, 38)),
    (-0.79382, 0.6972, None),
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
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
