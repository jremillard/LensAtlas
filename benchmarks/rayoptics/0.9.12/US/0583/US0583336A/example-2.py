"""US0583336A/example-2: camera lens, 6 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 4

ROWS = [  # radius (0 is flat), thickness, index
    (0.3147, 0.0308, 1.57244),  # 1
    (1.5424, 0.0026, None),
    (0.3599, 0.0514, 1.57244),
    (-0.437, 0.0411, 1.57631),
    (0.1954, 0.0514, None),  # 5
    (0.0, 0.0514, None),  # 6: stop
    (-0.1954, 0.0411, 1.57631),
    (0.437, 0.0514, 1.57244),
    (-0.3599, 0.0026, None),
    (-1.5424, 0.0308, 1.57244),  # 10
    (-0.3147, 0.8121, None),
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
print(json.dumps(out))
