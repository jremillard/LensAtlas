"""US8094385B2/embodiment-3: camera lens, 10 elements, 51.53 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 51.53 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-92.182, 2.0, (1.69895, 30.05)),  # 1
    (53.861, 7.5, None),
    (70.104, 8.902, (1.83481, 42.72)),
    (-90.662, 10.855, None),
    (42.149, 5.189, (1.90366, 31.32)),  # 5
    (104.829, 0.2, None),
    (28.679, 4.0, (1.90366, 31.32)),
    (34.73, 1.717, None),
    (47.625, 1.9, (1.69895, 30.05)),
    (20.508, 7.736, None),  # 10
    (0.0, 6.364, None),  # 11: stop
    (-27.699, 1.8, (1.75211, 25.05)),
    (84.671, 10.0, (1.618, 63.4)),
    (-21.121, 2.0, (1.84666, 23.78)),
    (-33.695, 0.2, None),  # 15
    (-192.166, 5.536, (1.90366, 31.32)),
    (-57.259, 0.2, None),
    (141.342, 3.783, (1.90366, 31.32)),
    (-247.927, 32.6, None),
    (0.0, 2.0, (1.5168, 64.2)),  # 20
    (0.0, 3.063179, None),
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
print(json.dumps(out))
