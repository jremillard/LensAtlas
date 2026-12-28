"""US2670659A/example-2: camera lens, 5 elements, 1 mm, f/5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 5.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.23539, 0.05347, (1.59142, 58.4)),  # 1
    (0.47846, 0.00164, None),
    (0.23539, 0.01601, (1.728, 28.4)),
    (0.17538, 0.07302, None),
    (0.0, 0.05001, None),  # 5: stop
    (-0.23539, 0.01177, (1.51443, 54.7)),
    (1.01977, 0.05243, (1.65953, 57)),
    (-0.20191, 0.00779, None),
    (-0.17538, 0.01601, (1.60266, 38.4)),
    (-0.23539, 0.8447, None),  # 10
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
