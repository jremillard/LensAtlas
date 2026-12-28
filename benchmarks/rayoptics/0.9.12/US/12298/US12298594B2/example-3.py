"""US12298594B2/example-3: microscope objective, 16 elements, 3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given in the patent
EPD = 0.375004

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 11.0094, None),  # 1
    (0.0, -11.0094, None),
    (-22.3402, 1.8, 1.50859),
    (7.17567, 8.10609, None),
    (-44.43423, 3.3, 1.46801),  # 5
    (-8.70272, 0.18, None),
    (36.35888, 2.1, 1.50859),
    (10.43492, 14.55939, None),
    (282.21761, 4.8, 1.46801),
    (-70.75262, 11.35333, None),  # 10
    (-14.2695, 2.4, 1.50859),
    (-323.27566, 0.18, None),
    (132.70794, 7.8, 1.46801),
    (-22.8897, 0.18, None),
    (-138.82139, 3.0, 1.50859),  # 15
    (37.64485, 0.70327, None),
    (40.45785, 10.8, 1.46801),
    (-31.07047, 0.18, None),
    (-321.91029, 3.0, 1.50859),
    (35.04481, 1.03422, None),  # 20
    (40.75363, 8.1, 1.46801),
    (-76.13994, 0.18, None),
    (42.70689, 6.6, 1.46801),
    (-143.05865, 3.06598, None),
    (-40.96987, 2.4, 1.50859),  # 25
    (-257.26589, 0.18, None),
    (32.6875, 3.0, 1.50859),
    (19.97397, 1.6088, None),
    (23.15263, 7.2, 1.46801),
    (-317.70608, 0.18, None),  # 30
    (16.329, 6.0, 1.46801),
    (43.20947, 0.18, None),
    (10.53277, 6.3, 1.46801),
    (31.08631, 6.26999, None),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))
