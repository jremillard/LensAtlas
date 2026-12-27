"""US7268955B2/example-4: zoom lens, 21 elements, 35.5 to 98.5 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d9, d18, d25, d32, d40
    1: (35.5, 2.04, 3.6, 38.24231, 1.83713, 8.05722, 40.08196),
    2: (59.2, 2.04, 18.8028, 17.07717, 4.31757, 5.57678, 46.03889),
    3: (98.5, 2.04, 34.98754, 1.8, 8.39435, 1.5, 45.11561),
}


def rows(d9, d18, d25, d32, d40):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (294.7069, 4.5, (1.51633, 64.14)),  # 1
        (73.605, 6.659, None),
        (176.9569, 7.2, (1.60311, 60.64)),
        (-1692.8812, 12.15811, None),
        (206.7398, 8.2, (1.6779, 55.34)),  # 5
        (-150.6413, 4.0, (1.76182, 26.52)),
        (526.4049, 0.2, None),
        (70.0284, 10.819, (1.497, 81.54)),
        (-247.369, d9, None),
        (365.846, 2.4, (1.51633, 64.14)),  # 10
        (33.5333, 5.0899, None),
        (-483.2895, 2.2, (1.48749, 70.23)),
        (49.2289, 6.4473, (1.80518, 25.42)),
        (-77.7269, 0.7356, None),
        (-145.6193, 2.0, (1.713, 53.87)),  # 15
        (57.5197, 5.8007, None),
        (-31.2654, 5.1715, (1.69895, 30.13)),
        (-83.4383, d18, None),
        (0.0, 2.0, None),  # 19: stop
        (107.8266, 4.0, (1.72916, 54.68)),  # 20
        (-163.6507, 0.2, None),
        (41.3947, 8.5699, (1.497, 81.54)),
        (-56.3516, 1.5494, None),
        (-51.7375, 2.1, (1.7495, 35.28)),
        (-110.7758, d25, None),  # 25
        (-126.408, 1.9, (1.62004, 36.26)),
        (55.6482, 7.1386, None),
        (-25.213, 2.1, (1.62004, 36.26)),
        (-162.4763, 4.8, (1.80518, 25.42)),
        (-47.9498, 0.2, None),  # 30
        (-805.7123, 8.2176, (1.43875, 94.93)),
        (-34.9001, d32, None),
        (4053.4647, 4.7033, (1.497, 81.54)),
        (-77.3059, 0.2, None),
        (129.5582, 5.6286, (1.497, 81.54)),  # 35
        (-90.5978, 3.4846, None),
        (-44.1072, 2.5, (1.7495, 35.28)),
        (-814.7874, 0.2, None),
        (67.201, 4.6, (1.7432, 49.34)),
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
