"""US5546232A/embodiment-3: camera lens, 7 elements, 35.96 mm, f/3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 35.96 / 3.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.54, 1.65, (1.7725, 49.6)),  # 1
    (16.866, 6.51, None),
    (-103.932, 1.6, (1.8061, 40.9)),
    (-518.96, 0.1, None),
    (22.598, 2.77, (1.80518, 25.4)),  # 5
    (31.345, 27.99, None),
    (0.0, 1.2, None),  # 7: stop
    (47.904, 3.21, (1.6968, 55.5)),
    (-47.904, 0.1, None),
    (15.447, 4.81, (1.51633, 64.1)),  # 10
    (-43.109, 5.61, (1.834, 37.2)),
    (15.15, 3.68, None),
    (-67.864, 2.44, (1.58267, 46.4)),
    (-25.449, 42.5938, None),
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
