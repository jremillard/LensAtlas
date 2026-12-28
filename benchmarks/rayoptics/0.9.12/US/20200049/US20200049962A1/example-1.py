"""US20200049962A1/example-1: zoom lens, 20 elements, 81.6 to 392 mm, f/4.56 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, d5, d13, d18, d21, d33
    1: (81.6, 4.56, 8.225, 27.059, 5.388, 26.684, 52.7972),
    2: (200, 5.38, 45.191, 15.341, 17.106, 11.153, 68.3268),
    3: (392, 5.85, 64.292, 3.056, 29.391, 2.382, 77.0988),
}


def rows(d5, d13, d18, d21, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (182.816, 2.5, (1.90265, 35.7)),  # 1
        (92.566, 10.0, (1.49782, 82.6)),
        (-707.416, 0.1, None),
        (83.365, 9.2, (1.437, 95)),
        (1420.361, d5, None),  # 5
        (117.082, 6.4, (1.801, 34.9)),
        (-117.044, 2.2, (1.49782, 82.6)),
        (61.183, 5.81, None),
        (-265.081, 2.0, (1.816, 46.6)),
        (30.785, 4.6, (1.80518, 25.5)),  # 10
        (92.264, 6.2, None),
        (-56.342, 2.0, (1.83481, 42.7)),
        (158.965, d13, None),
        (112.252, 4.6, (1.59319, 67.9)),
        (-78.685, 0.1, None),  # 15
        (67.612, 1.8, (1.90366, 31.3)),
        (35.499, 6.4, (1.59319, 67.9)),
        (-238.177, d18, None),
        (-58.467, 1.6, (1.72916, 54.6)),
        (38.999, 3.6, (1.90265, 35.7)),  # 20
        (146.9, d21, None),
        (0.0, 2.0, None),  # 22: stop
        (124.142, 3.4, (1.744, 44.8)),
        (-124.142, 0.1, None),
        (26.615, 6.8, (1.48749, 70.3)),  # 25
        (0.0, 2.0, (1.95, 29.4)),
        (26.437, 4.8, (1.51742, 52.2)),
        (0.0, 17.6, None),
        (176.178, 6.0, (1.64769, 33.7)),
        (-19.703, 1.6, (1.603, 65.4)),  # 30
        (0.0, 11.27, None),
        (-22.131, 1.6, (1.83481, 42.7)),
        (-33.748, d33, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
