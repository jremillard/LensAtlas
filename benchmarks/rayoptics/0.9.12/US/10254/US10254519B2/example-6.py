"""US10254519B2/example-6: zoom lens, 19 elements, 119.18 to 177.38 mm, f/3.95 to 5.89. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d25, d29, d32, d34
    1: (119.18, 3.95, 34.553, 2.0, 18.08, 38.523127),
    2: (177.38, 5.89, 2.0, 9.14, 3.422, 78.599726),
}


def rows(d25, d29, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.0, (1.85026, 32.35)),  # 1
        (56.8883, 1.649, None),
        (124.9181, 4.379, (1.603, 65.44)),
        (-127.8506, 0.2, None),
        (171.7477, 2.744, (1.6968, 55.52)),  # 5
        (840.2199, 0.2, None),
        (46.5273, 6.562, (1.58913, 61.22)),
        (-246.7529, 1.225, None),
        (-170.8435, 1.0, (1.7495, 35.25)),
        (64.7889, 3.527, None),  # 10
        (-252.2897, 4.446, (1.84666, 23.78)),
        (-44.8697, 1.0, (1.61772, 49.81)),
        (-294.6484, 21.864, None),
        (0.0, 11.373, None),  # 14: stop
        (0.0, 3.92, (1.713, 53.96)),  # 15
        (-57.5145, 0.2, None),
        (-133.5302, 1.0, (1.7495, 35.25)),
        (26.3766, 7.203, (1.72916, 54.61)),
        (-110.0333, 1.0, None),
        (-305.2666, 1.0, (1.8061, 40.97)),  # 20
        (23.4577, 5.326, (1.80518, 25.45)),
        (79.5177, 6.154, None),
        (-36.1917, 1.0, (1.56883, 56)),
        (-90.6448, 2.774, (1.84666, 23.78)),
        (-60.2418, d25, None),  # 25
        (85.1915, 7.561, (1.5168, 63.88)),
        (-167.467, 0.2, None),
        (99.8163, 6.384, (1.48749, 70.31)),
        (-243.9644, d29, None),
        (69.8943, 8.734, (1.48749, 70.31)),  # 30
        (-95.2187, 5.94, (1.84666, 23.78)),
        (516.9219, d32, None),
        (-267.7912, 1.0, (1.6968, 55.52)),
        (42.0797, d34, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
