"""US7268955B2/example-2: zoom lens, 21 elements, 35.5 to 98.5 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d9, d18, d25, d32, d40
    1: (35.5, 2.04, 1.0, 38.53468, 1.66216, 10.77598, 40.09922),
    2: (59.2, 2.04, 15.7081, 17.12815, 4.93999, 7.49814, 46.79775),
    3: (98.5, 2.04, 30.79632, 1.5, 10.90659, 1.53155, 47.33782),
}


def rows(d9, d18, d25, d32, d40):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (230.4647, 4.5, (1.51633, 64.14)),  # 1
        (70.3462, 7.6347, None),
        (254.8872, 8.7564, (1.51633, 64.14)),
        (-342.4924, 14.14114, None),
        (101.4896, 7.3363, (1.6779, 55.34)),  # 5
        (-793.0165, 4.0, (1.76182, 26.52)),
        (144.5062, 2.64224, None),
        (71.2808, 9.75, (1.497, 81.54)),
        (-216.8724, d9, None),
        (261.8076, 2.2227, (1.67003, 47.23)),  # 10
        (34.5641, 6.2959, None),
        (-114.5206, 2.2, (1.51742, 52.43)),
        (46.1393, 7.2039, (1.78472, 25.68)),
        (-76.8615, 2.2776, None),
        (-134.6644, 2.2454, (1.7495, 35.28)),  # 15
        (146.9013, 4.6689, None),
        (-34.2611, 3.376, (1.48749, 70.23)),
        (-252.7804, d18, None),
        (0.0, 1.5, None),  # 19: stop
        (91.3676, 4.6212, (1.72916, 54.68)),  # 20
        (-196.8329, 0.112, None),
        (48.7795, 10.3931, (1.497, 81.54)),
        (-54.0172, 1.518, None),
        (-50.4396, 2.5, (1.68893, 31.07)),
        (-174.4774, d25, None),  # 25
        (-128.4933, 2.5084, (1.62004, 36.26)),
        (65.4196, 6.9346, None),
        (-27.2588, 2.5, (1.62004, 36.26)),
        (-276.0557, 4.8512, (1.80518, 25.42)),
        (-47.6494, 0.1021, None),  # 30
        (-151.3743, 5.0693, (1.497, 81.54)),
        (-43.0894, d32, None),
        (261.1296, 6.7533, (1.497, 81.54)),
        (-48.8666, 0.2, None),
        (84.3111, 4.9058, (1.48749, 70.23)),  # 35
        (-173.3058, 2.4696, None),
        (-50.3376, 2.5672, (1.801, 34.97)),
        (182.7879, 0.2, None),
        (59.7671, 9.1154, (1.72916, 54.68)),
        (0.0, d40, None),  # 40
        (0.0, 4.5, (1.51633, 64.14)),
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
