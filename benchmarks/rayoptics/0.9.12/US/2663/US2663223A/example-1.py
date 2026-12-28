"""US2663223A/example-1: zoom lens, 10 elements, 230 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 230 / 6.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (182.7, 7.85, (1.623, 36)),  # 1
    (80.29, 28.0, (1.572, 57.7)),
    (0.0, 112.75, None),
    (357, 5.14, (1.572, 57.7)),
    (40.64, 14.19, (1.623, 39.6)),  # 5
    (77.84, 27.46, None),
    (-77.84, 14.19, (1.623, 39.6)),
    (-40.64, 5.14, (1.572, 57.7)),
    (-357, 112.75, None),  # 9: stop
    (0.0, 28.0, (1.572, 57.7)),  # 10
    (-80.29, 7.85, (1.623, 36)),
    (-182.7, 2.5, None),
    (142.1, 34.5, (1.517, 60.6)),
    (-99.4, 7.37, (1.7, 30.3)),
    (-261.2, 207.4672, None),  # 15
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
