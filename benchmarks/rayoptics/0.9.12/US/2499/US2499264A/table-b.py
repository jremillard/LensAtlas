"""US2499264A/table-b: camera lens, 5 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.5373, 0.1166, (1.691, 54.8)),  # 1
    (1.547, 0.0, None),
    (0.2505, 0.1049, (1.613, 57.6)),
    (0.5793, 0.0152, (1.7, 30.3)),
    (0.1964, 0.1389, None),  # 5
    (0.0, 0.1399, None),  # 6: stop
    (-0.2153, 0.0912, (1.613, 36.9)),
    (-0.3187, 0.0, None),
    (2.99, 0.142, (1.621, 60.3)),
    (-0.5782, 0.4434, None),  # 10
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
