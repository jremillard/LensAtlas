"""US2363712A/example-1: camera lens, 5 elements, 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.6433, 0.0578, (1.644, 48.3)),  # 1
    (1.69, 0.0, None),
    (0.3707, 0.0852, (1.613, 53.3)),
    (1.469, 0.0216, None),
    (0.0, 0.02, None),  # 5: stop
    (-2.444, 0.0152, (1.652, 33.5)),
    (0.413, 0.0406, None),
    (2.93, 0.0155, (1.641, 29.9)),
    (0.4512, 0.066, None),
    (0.852, 0.0568, (1.644, 48.3)),  # 10
    (-0.5847, 0.7477, None),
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
