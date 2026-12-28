"""US4764000A/embodiment-8: camera lens, 8 elements, 100 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 100 / 2.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-526.906, 3.2, (1.51823, 58.96)),  # 1
    (-112.249, 0.15, None),
    (38.629, 5.0, (1.691, 54.75)),
    (144.829, 0.15, None),
    (26.209, 5.5, (1.691, 54.75)),  # 5
    (74.864, 0.33, None),
    (93.593, 2.5, (1.74, 31.72)),
    (19.714, 5.0, None),
    (212.931, 2.5, (1.6968, 56.47)),
    (51.495, 3.85, None),  # 10
    (0.0, 4.85, None),  # 11: stop
    (-25.443, 3.38, (1.834, 37.05)),
    (-26.167, 24.0, None),
    (-27.741, 2.8, (1.80741, 31.59)),
    (-33.723, 0.15, None),  # 15
    (133.487, 4.0, (1.58913, 61.11)),
    (-80.018, 43.153, None),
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
