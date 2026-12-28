"""US2645974A/example-1: camera lens, 6 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.603, 0.068, (1.5638, 60.7)),  # 1
    (2.595, 0.005, None),
    (0.472, 0.098, (1.6237, 47)),
    (-3, 0.024, (1.5955, 39.2)),
    (0.323, 0.05, None),  # 5
    (0.0, 0.05, None),  # 6: stop
    (-0.331, 0.017, (1.5785, 41.7)),
    (0.798, 0.124, (1.6204, 60.3)),
    (-0.428, 0.004, None),
    (0.0, 0.09, (1.6204, 60.3)),  # 10
    (-0.866, 0.8002, None),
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
