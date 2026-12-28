"""US2896506A/example-1: camera lens, 7 elements, 1 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.6024, 0.1, (1.7197, 50.2)),  # 1
    (1.398, 0.0028, None),
    (0.3943, 0.1361, (1.662, 57.7)),
    (4.792, 0.025, (1.6206, 38)),
    (0.2439, 0.1155, None),  # 5
    (0.0, 0.1289, None),  # 6: stop
    (-0.2562, 0.0428, (1.785, 25.9)),
    (-0.3443, 0.0028, None),
    (-1.516, 0.1472, (1.7197, 50.2)),
    (-0.4267, 0.0028, None),  # 10
    (1.944, 0.0889, (1.691, 54.1)),
    (-2.903, 0.0333, (1.785, 25.9)),
    (5.855, 0.5637, None),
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
