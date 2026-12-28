"""US2833181A/example-1: camera lens, 4 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.8, 5.79, (1.52542, 64.5)),  # 1
    (-42.63, 1.89, (1.66755, 41.9)),
    (64.55, 20.11, None),
    (0.0, 6.0, None),  # 4: stop
    (62.95, 2.63, (1.691, 54.8)),  # 5
    (-182.82, 31.89, None),
    (-25.79, 1.58, (1.54814, 45.9)),
    (-72.08, 36.1, None),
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
