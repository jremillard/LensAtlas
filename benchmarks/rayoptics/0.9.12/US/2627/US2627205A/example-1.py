"""US2627205A/example-1: camera lens, 6 elements, 1 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 486.1327  # nm
STOP = 7
EPD = 1 / 2.3

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.64174, 0.06108, 1.62856),  # 1
    (1.78419, 0.00394, None),
    (0.44511, 0.0729, 1.66758),
    (1.08963, 0.0729, None),
    (0.97278, 0.04138, 1.63245),  # 5
    (0.2754, 0.08867, None),
    (0.0, 0.09556, None),  # 7: stop
    (-0.2754, 0.03941, 1.66045),
    (1.78419, 0.08079, 1.66782),
    (-0.40689, 0.00197, None),  # 10
    (3.63341, 0.05911, 1.70254),
    (-0.62343, 0.698, None),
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
