"""US2687063A/example-2: camera lens, 6 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.7751, 0.1192, (1.623, 56.2)),  # 1
    (2.6375, 0.002, None),
    (0.6182, 0.2735, (1.653, 33.5)),  # 3: stop
    (0.3048, 0.3016, None),
    (-0.3227, 0.0755, (1.62, 36.2)),  # 5
    (0.3957, 0.2095, (1.623, 60.3)),
    (-0.5197, 0.002, None),
    (0.0, 0.088, (1.612, 58.5)),
    (-1.102, 0.002, None),
    (1.7553, 0.0764, (1.612, 58.5)),  # 10
    (-1.443, 0.8136, None),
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
