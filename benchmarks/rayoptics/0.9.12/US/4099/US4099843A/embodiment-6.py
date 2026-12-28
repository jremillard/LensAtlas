"""US4099843A/embodiment-6: camera lens, 7 elements, 100 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.171, 10.22, (1.83481, 42.82)),  # 1
    (379.002, 0.19, None),
    (54.883, 10.78, (1.834, 37.19)),
    (81.41, 2.88, None),
    (126.319, 3.29, (1.72825, 28.46)),  # 5
    (34.304, 16.54, None),
    (0.0, 17.41, None),  # 7: stop
    (-32.819, 3.11, (1.84666, 23.9)),
    (-105.769, 11.49, (1.6779, 55.33)),
    (-47.662, 0.19, None),  # 10
    (-163.417, 10.95, (1.7725, 49.6)),
    (-57.517, 0.19, None),
    (174.05, 5.82, (1.79952, 42.24)),
    (-435.498, 74.62, None),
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
