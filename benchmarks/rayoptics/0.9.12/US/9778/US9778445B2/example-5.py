"""US9778445B2/example-5: zoom lens, 26 elements, 11.573 to 418.895 mm, f/2.67 to 6.64. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d8, d17, d26, d31
    1: (11.573, 2.67, 2.245, 72.658, 3.0, 52.258),
    2: (44.462, 3.53, 37.057, 37.846, 17.419, 37.839),
    3: (418.895, 6.64, 73.521, 1.382, 36.356, 18.902),
}


def rows(d8, d17, d26, d31):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.809, 2.01, (1.58339, 61.51)),  # 1
        (51.97341, 13.902, (1.497, 81.54)),
        (-562.9542, 0.1, None),
        (74.85762, 2.0, (1.69209, 48.97)),
        (42.66922, 13.628, (1.497, 81.54)),  # 5
        (-299.05772, 0.691, None),
        (-263.66968, 2.0, (1.69784, 55.86)),
        (204.66438, d8, None),
        (-204.46844, 1.0, (1.80001, 48)),
        (43.11333, 2.722, None),  # 10
        (-59.60573, 1.0, (1.8, 48)),
        (60.88263, 0.2, None),
        (44.58596, 5.972, (1.78938, 25.53)),
        (-28.59457, 0.81, (1.53195, 59.42)),
        (69.25686, 1.92, None),  # 15
        (-48.65029, 0.908, (1.8, 46.48)),
        (95.65677, d17, None),
        (257.81491, 5.751, (1.56268, 56.8)),
        (-15.77386, 1.0, (1.89999, 36.99)),
        (-52.63438, 3.032, None),  # 20
        (1394.1391, 4.689, (1.6821, 46.45)),
        (-26.77273, 0.1, None),
        (66.14982, 4.787, (1.61626, 62.11)),
        (-28.38781, 0.8, (1.89999, 37.5)),
        (-160.89785, 3.0, None),  # 25
        (0.0, d26, None),  # 26: stop
        (-59.53123, 1.159, (1.82978, 39.71)),
        (64.65986, 0.882, None),
        (-56.65936, 3.767, (1.80249, 26.43)),
        (-16.80782, 0.81, (1.66429, 58.29)),  # 30
        (191.15137, d31, None),
        (25.73095, 6.432, (1.497, 81.54)),
        (-147.81297, 0.143, None),
        (30.44264, 1.108, (1.79036, 48.93)),
        (16.64113, 8.538, (1.497, 81.54)),  # 35
        (-33.63077, 0.376, None),
        (-30.15467, 0.8, (1.75305, 47.38)),
        (-791.72538, 6.609, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 3.5, None),  # 40
        (26.37182, 5.113, (1.47999, 58.75)),
        (-27.82235, 1.125, (1.70705, 56.15)),
        (252.6993, 3.491, None),
        (273.83488, 0.81, (1.62359, 60.99)),
        (10.06816, 4.599, (1.47999, 58.75)),  # 45
        (100.00089, 5.0, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 13.811, None),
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
