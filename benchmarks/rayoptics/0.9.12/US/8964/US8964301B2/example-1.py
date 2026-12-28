"""US8964301B2/example-1: zoom lens, 15 elements, 1 to 1.29 mm, f/2 to 2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 124.569
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d12, d16, d18, d27, d31
    1: (1.0, 2.0, 0.798, 2.967, 0.375, 0.026, 0.000739),
    2: (1.19, 2.39, 0.365, 2.346, 1.175, 0.279, 0.001498),
    3: (1.29, 2.57, 0.211, 2.008, 1.546, 0.399, 0.001983),
}


def rows(d12, d16, d18, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (4.079, 0.575, (1.7725, 49.6)),  # 1: stop
        (11.07, 0.01, None),
        (3.187, 0.13, (1.7725, 49.6)),
        (1.568, 0.542, None),
        (5.365, 0.109, (1.7725, 49.6)),  # 5
        (1.919, 0.522, None),
        (-4.262, 0.088, (1.8467, 23.78)),
        (4.262, 0.769, None),
        (-2.883, 0.105, (1.6204, 60.29)),
        (-5.244, 0.112, None),  # 10
        (-2.949, 0.34, (1.5955, 39.24)),
        (-2.198, d12, None),
        (0.0, 0.262, (1.834, 37.16)),
        (-5.34, 0.01, None),
        (4.059, 0.263, (1.7725, 49.6)),  # 15
        (16.684, d16, None),
        (5.817, 0.2, (1.4875, 70.23)),
        (-6.835, d18, None),
        (2.269, 0.2, (1.5317, 48.84)),
        (1.471, 0.157, None),  # 20
        (17.174, 0.194, (1.4875, 70.23)),
        (-2.725, 0.102, None),
        (-1.348, 0.067, (1.8061, 33.27)),
        (2.667, 0.389, (1.497, 81.54)),
        (-2.048, 0.195, None),  # 25
        (7.636, 0.526, (1.4875, 70.23)),
        (-1.8, d27, None),
        (4.437, 0.347, (1.5168, 64.2)),
        (-6.015, 0.987, None),
        (0.0, 1.559, (1.5168, 64.2)),  # 30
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
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number)).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))
