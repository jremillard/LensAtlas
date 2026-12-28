"""US2732762A/example-1: camera lens, 4 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.24, 10.2, (1.69467, 55)),  # 1
    (1496.2, 6.0, None),
    (-76.08, 2.8, (1.62588, 35.6)),
    (33.47, 4.4, None),
    (0.0, 3.0, None),  # 5: stop
    (-668.34, 2.3, (1.52944, 51.8)),
    (40.39, 9.5, (1.69467, 55)),
    (-51.58, 81.4983, None),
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
