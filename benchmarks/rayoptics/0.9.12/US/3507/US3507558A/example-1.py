"""US3507558A/example-1: camera lens, 8 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.2117, 0.10833, (1.713, 53.9)),  # 1
    (0.0, 0.00278, None),
    (1.3889, 0.06111, (1.5168, 64.2)),
    (0.4778, 0.31111, None),
    (0.8945, 0.22778, (1.66755, 41.9)),  # 5
    (-1.5278, 0.29167, (1.51454, 54.62)),
    (0.9444, 0.05592, None),
    (0.0, 0.0913, None),  # 8: stop
    (-0.5992, 0.02778, (1.7847, 26.1)),
    (1.0775, 0.19444, (1.74443, 49.4)),  # 10
    (-0.7172, 0.00278, None),
    (-3.0556, 0.08333, (1.76684, 46.2)),
    (-1.0691, 0.00278, None),
    (3.6111, 0.06944, (1.744, 44.9)),
    (-2.1958, 1.1337, None),  # 15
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
