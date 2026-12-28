"""US9250427B2/example-5: zoom lens, 15 elements, 10 to 12.82 mm, f/2.05 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, object distance, d8, d10, d12, d16, d18, d27, d31
    1: (10.0, 2.05, 1e10, 6.8776, 2.091, 8.1448, 29.2449, 5.7333, 1.0563, 0.00079),
    2: (12.9, 2.63, 1e10, 6.8776, 2.091, 2.3165, 19.5347, 17.2528, 5.0754, 0.001),
    3: (9.97, 2.05, 1300.0, 7.8916, 1.8882, 7.4429, 29.2449, 5.7333, 1.0563, 0.000778),
    4: (12.87, 2.63, 1300.0, 7.8916, 1.8882, 1.6145, 19.5347, 17.2528, 5.0754, 0.001078),
    5: (9.92, 2.05, 480.0, 9.3757, 1.6176, 6.4067, 29.2449, 5.7333, 1.0563, 0.000729),
    6: (12.82, 2.63, 480.0, 9.3757, 1.6176, 0.5784, 19.5347, 17.2528, 5.0754, 0.000898),
}


def rows(d8, d10, d12, d16, d18, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.3539, 4.9936, (1.7725, 49.6)),  # 1: stop
        (134.3574, 0.1036, None),
        (28.4845, 1.2948, (1.7725, 49.6)),
        (15.4803, 5.1328, None),
        (46.4711, 1.0876, (1.7725, 49.6)),  # 5
        (18.4127, 5.3798, None),
        (-39.2386, 0.8801, (1.84666, 23.78)),
        (41.532, d8, None),
        (-27.1317, 1.0514, (1.62041, 60.29)),
        (-48.9235, d10, None),  # 10
        (-29.4896, 2.742, (1.59551, 39.24)),
        (-21.3001, d12, None),
        (0.0, 2.619, (1.834, 37.16)),
        (-53.2809, 0.1037, None),
        (40.4993, 2.6337, (1.7725, 49.6)),  # 15
        (166.4782, d16, None),
        (58.0447, 1.4926, (1.48749, 70.23)),
        (-68.2003, d18, None),
        (22.6358, 1.1414, (1.53172, 48.84)),
        (14.676, 1.4685, None),  # 20
        (171.3657, 1.8837, (1.48749, 70.23)),
        (-27.192, 0.9804, None),
        (-13.4521, 0.6782, (1.8061, 33.27)),
        (26.6124, 3.8319, (1.497, 81.54)),
        (-20.4337, 1.9283, None),  # 25
        (76.1922, 5.6175, (1.48749, 70.23)),
        (-17.9649, d27, None),
        (44.272, 3.3653, (1.5168, 64.2)),
        (-60.0206, 9.8498, None),
        (0.0, 15.5519, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
