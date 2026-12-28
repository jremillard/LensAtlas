"""US3864027A/example-1: telephoto lens, 5 elements, 1 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 6.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.22205, 0.02996, (1.48749, 70.1)),  # 1
    (-0.41049, 0.02693, None),
    (-0.31939, 0.01864, (1.7495, 35.2)),
    (-1.0941, 0.00506, None),
    (-1.72402, 0.02122, (1.5927, 35.6)),  # 5
    (0.0, 0.2435, None),
    (0.0, 0.11251, None),  # 7: stop
    (-0.12905, 0.00917, (1.651, 56.2)),
    (5.90492, 0.02928, None),
    (1.26755, 0.01305, (1.60342, 38)),  # 10
    (-0.24132, 0.2416, None),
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
