"""US7542219B2/embodiment-1: camera lens, 6 elements, 67.74 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 67.74 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.47, 4.39, (1.69799, 55.5)),  # 1
    (112.728, 0.17, None),
    (19.182, 4.08, (1.68159, 57.5)),
    (33.855, 3.8, None),
    (40.345, 1.15, (1.79425, 25.5)),  # 5
    (13.258, 6.561, None),
    (0.0, 2.779, None),  # 7: stop
    (-25.121, 1.0, (1.67648, 44)),
    (-91.171, 1.6, (1.54354, 60.1)),
    (-46.171, 2.8, None),  # 10
    (112.557, 2.4, (1.801, 35)),
    (-49.502, 37.8, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
