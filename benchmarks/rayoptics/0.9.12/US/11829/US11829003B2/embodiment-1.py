"""US11829003B2/embodiment-1: camera lens, 10 elements, 70 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 70 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.1102, 6.949, (1.92286, 20.88)),  # 1
    (158.4905, 0.1, None),
    (27.8257, 6.849, (1.497, 81.61)),
    (2251.825, 1.3, (1.92286, 20.88)),
    (21.2169, 1.431, None),  # 5
    (27.3929, 4.185, (1.7725, 49.62)),
    (185.9536, 1.25809, None),
    (458.1062, 1.3, (1.713, 53.94)),
    (24.8847, 7.57448, None),
    (0.0, 1.5, None),  # 10: stop
    (63.7961, 1.3, (1.92286, 20.88)),
    (23.906, 3.451, (1.7725, 49.62)),
    (122.1607, 11.703, None),
    (-49.2877, 1.3, (1.497, 81.61)),
    (-139.694, 0.1, None),  # 15
    (100.9414, 4.823, (2.001, 29.13)),
    (-40.1384, 6.469, None),
    (-31.1879, 1.3, (1.54072, 47.2)),
    (-267.223, 18.419, None),
    (0.0, 2.5, (1.5168, 64.2)),  # 20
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl / 1.5168}
# From surface 19, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[18:-1])
)
print(json.dumps(out))
