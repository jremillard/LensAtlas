"""US9671596B2/table-1: telephoto lens, 10 elements, 195.998 mm, f/3.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 195.998 / 3.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (126.986, 6.449, (1.48749, 70.23)),  # 1
    (679.711, 2.0, None),
    (52.008, 10.412, (1.497, 81.54)),
    (133.435, 18.71, None),
    (72.403, 2.0, (1.7725, 49.6)),  # 5
    (30.114, 11.959, (1.497, 81.61)),
    (1931.805, 1.1, None),
    (46.268, 8.5, (1.497, 81.61)),
    (-90.298, 2.0, (1.6968, 55.53)),
    (50.008, 10.555, None),  # 10
    (0.0, 11.0, None),  # 11: stop
    (-272.027, 2.1, (1.84666, 23.78)),
    (-58.125, 1.0, (1.65412, 39.68)),
    (33.116, 23.68, None),
    (156.817, 1.0, (1.7847, 26.29)),  # 15
    (59.134, 15.5, None),
    (67.376, 4.264, (1.834, 37.16)),
    (-111.407, 35.658379, None),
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
