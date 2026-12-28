"""US2824492A/example-3: telephoto lens, 6 elements, 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.59006, 0.08962, (1.5163, 64)),  # 1
    (-0.59499, 0.03142, (1.6727, 32.2)),
    (1.88654, 0.0047, None),
    (0.30683, 0.0547, (1.6228, 56.9)),
    (0.84308, 0.2055, None),  # 5
    (0.0, 0.18997, None),  # 6: stop
    (-0.12739, 0.02328, (1.6727, 32.2)),
    (-0.15067, 0.01164, (1.623, 58.1)),
    (-0.48094, 0.06634, (1.5174, 52.2)),
    (-0.18829, 0.224, None),  # 10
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
