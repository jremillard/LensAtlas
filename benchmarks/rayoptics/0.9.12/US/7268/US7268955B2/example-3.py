"""US7268955B2/example-3: zoom lens, 21 elements, 35.5 to 98.5 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d9, d18, d25, d32, d40
    1: (35.5, 2.04, 3.8, 37.66545, 1.89124, 7.97657, 40.10912),
    2: (59.2, 2.04, 18.87409, 16.68848, 4.27802, 5.58979, 46.00909),
    3: (98.5, 2.04, 34.95436, 1.5, 8.3678, 1.5, 45.0989),
}


def rows(d9, d18, d25, d32, d40):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (313.8082, 4.5, (1.51633, 64.14)),  # 1
        (72.6405, 9.2208, None),
        (195.1728, 7.5, (1.60311, 60.64)),
        (-672.762, 13.67432, None),
        (130.8382, 8.2, (1.6779, 55.34)),  # 5
        (-273.3399, 4.0, (1.76182, 26.52)),
        (202.8899, 3.10952, None),
        (73.2742, 10.7436, (1.497, 81.54)),
        (-216.3256, d9, None),
        (196.661, 2.4, (1.51633, 64.14)),  # 10
        (30.894, 6.0148, None),
        (-125.5495, 2.2, (1.48749, 70.23)),
        (48.1609, 6.4793, (1.80518, 25.42)),
        (-78.72, 0.5488, None),
        (-217.4463, 2.0, (1.713, 53.87)),  # 15
        (72.6957, 5.287, None),
        (-33.7543, 2.5724, (1.69895, 30.13)),
        (-109.8588, d18, None),
        (0.0, 1.5, None),  # 19: stop
        (114.8984, 4.0, (1.72916, 54.68)),  # 20
        (-152.555, 0.2, None),
        (42.4833, 8.3291, (1.497, 81.54)),
        (-52.2912, 1.5213, None),
        (-48.6852, 2.1, (1.7495, 35.28)),
        (-107.1729, d25, None),  # 25
        (-115.504, 1.9, (1.62004, 36.26)),
        (59.991, 7.0656, None),
        (-23.8258, 2.1, (1.62004, 36.26)),
        (-130.1579, 4.8, (1.80518, 25.42)),
        (-43.4686, 0.2, None),  # 30
        (-129.709, 7.2073, (1.43875, 94.93)),
        (-33.0039, d32, None),
        (497.273, 5.8504, (1.497, 81.54)),
        (-63.2685, 0.2, None),
        (88.062, 5.9818, (1.497, 81.54)),  # 35
        (-111.587, 3.4751, None),
        (-49.021, 2.5, (1.7495, 35.28)),
        (200.434, 0.2, None),
        (59.3242, 4.6, (1.7432, 49.34)),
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
