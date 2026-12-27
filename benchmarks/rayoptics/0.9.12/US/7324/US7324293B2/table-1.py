"""US7324293B2/table-1: camera lens, 8 elements, 20.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 20.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.251, 2.51, (1.58667, 55.1)),  # 1: stop
    (176.873, 0.1, None),
    (16.734, 1.2, (1.80015, 47)),
    (7.655, 3.37, None),
    (34.173, 1.2, (1.804, 46.6)),  # 5
    (10.493, 3.56, None),
    (16.332, 3.24, (1.79614, 25.4)),
    (-117.039, 4.28, None),
    (345.109, 2.92, (1.54026, 46.4)),
    (-10.178, 1.0, (1.80699, 28.7)),  # 10
    (36.388, 0.82, None),
    (-130.278, 2.79, (1.497, 81.6)),
    (-10.689, 0.1, None),
    (-236.485, 2.11, (1.71345, 54.5)),
    (-20.38, 37.807443, None),  # 15
]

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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
