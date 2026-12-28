"""US5227918A/embodiment-1: eyepiece, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.5061, 0.08, (1.60342, 38.01)),  # 1: stop
    (1.8615, 0.1754, None),
    (-2.9414, 0.1202, (1.7552, 27.51)),
    (1.4799, 0.3304, (1.60311, 60.7)),
    (-1.0382, 0.012, None),  # 5
    (1.2453, 0.332, (1.6935, 50.81)),
    (-2.4484, 0.012, None),
    (1.0943, 0.36, (1.60311, 60.7)),
    (-0.9415, 0.1275, (1.7495, 35.27)),
    (1.3548, 0.8739, None),  # 10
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
