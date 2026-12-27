"""US9423592B2/example-4: telephoto lens, 12 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.1746, 9.42, (1.58913, 61.14)),  # 1
    (-457.7296, 1.09, None),
    (50.8196, 9.15, (1.497, 81.54)),
    (-155.1633, 2.23, (1.72916, 54.68)),
    (96.4373, 2.25, None),  # 5
    (287.2067, 2.24, (1.51742, 52.15)),
    (24.2107, 8.42, (1.497, 81.54)),
    (122.6312, 0.07, None),
    (30.9571, 2.23, (1.51742, 52.15)),
    (22.3594, 7.48, None),  # 10
    (0.0, 5.89, None),  # 11: stop
    (-44.1057, 2.24, (1.48749, 70.45)),
    (18.6887, 8.99, (1.497, 81.54)),
    (-66.0952, 0.07, None),
    (71.8082, 10.47, (1.58913, 61.14)),  # 15
    (-105.322, 2.97, None),
    (33.8537, 3.71, (1.92286, 20.88)),
    (20.4058, 4.47, None),
    (-43.7766, 1.48, (1.43875, 94.93)),
    (35.5191, 3.37, None),  # 20
    (35.512, 4.1, (1.8044, 39.59)),
    (-105.6842, 21.13, None),
    (0.0, 1.71, (1.51633, 64.14)),
    (0.0, 3.67, None),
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))
