"""US3862794A/embodiment-2: camera lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (152.802, 15.74, (1.64, 60.3)),  # 1
    (651.702, 0.53, None),
    (184.493, 5.0, (1.50378, 66.8)),
    (43.128, 13.3, None),
    (80.507, 7.31, (1.50378, 66.8)),  # 5
    (55.504, 27.73, None),
    (329.365, 3.72, (1.50378, 66.8)),
    (67.631, 31.6, (1.72, 46)),
    (0.0, 3.571, None),
    (0.0, 10.189, None),  # 10: stop
    (3194.398, 21.77, (1.788, 47.5)),
    (-82.032, 4.58, None),
    (-75.997, 3.79, (1.76182, 26.6)),
    (223.486, 6.63, None),
    (-233.989, 10.43, (1.6968, 55.6)),  # 15
    (-74.255, 0.53, None),
    (447.901, 10.64, (1.6968, 55.6)),
    (-187.702, 134.5733, None),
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
print(json.dumps(out))
