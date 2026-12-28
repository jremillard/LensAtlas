"""US3552833A/example-1: camera lens, 6 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 6
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.6373, 0.06, 1.74795),  # 1
    (1.2995, 0.039, None),
    (0.2895, 0.1029, 1.69282),
    (1.1521, 0.0331, 1.67764),
    (0.1928, 0.09108, None),  # 5
    (0.0, 0.13232, None),  # 6: stop
    (-0.202, 0.0359, 1.7407),
    (-0.2853, 0.0028, None),
    (-1.1428, 0.0432, 1.62287),
    (-0.4434, 0.0028, None),  # 10
    (-0.5971, 0.044, 1.61521),
    (-0.3237, 0.6838, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
