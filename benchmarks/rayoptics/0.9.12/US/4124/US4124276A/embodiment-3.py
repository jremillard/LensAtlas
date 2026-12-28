"""US4124276A/embodiment-3: camera lens, 6 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.717, 8.64, (1.7495, 50.1)),  # 1
    (995.518, 9.37, None),
    (-71.607, 3.22, (1.6398, 34.7)),
    (35.967, 5.237, None),
    (0.0, 2.153, None),  # 5: stop
    (650.716, 2.53, (1.54072, 46.8)),
    (35.711, 10.69, (1.72, 52.1)),
    (-54.216, 2.76, None),
    (-49.647, 5.78, (1.6968, 55.5)),
    (-34.73, 2.44, None),  # 10
    (-31.559, 3.22, (1.57616, 41.4)),
    (-48.743, 75.797, None),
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
