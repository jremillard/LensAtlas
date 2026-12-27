"""US8922903B2/example-9: zoom lens, 14 elements, 1 to 1.7 mm, f/2.21 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d15, d17, d23, d27
    1: (1.0, 2.21, 0.5726, 0.0998, 0.3747, 0.0244, 0.1278, -0.000013),
    2: (1.304, 2.46, 0.3167, 0.2352, 0.3924, 0.0922, 0.1629, -0.000086),
    3: (1.7, 2.83, 0.077, 0.3502, 0.2866, 0.2503, 0.2352, -0.000018),
}


def rows(d6, d11, d15, d17, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.24, 0.1351, (1.8061, 33.27)),  # 1: stop
        (10.957, 0.3698, None),
        (6.9015, 0.0298, (1.7725, 49.6)),
        (0.7109, 0.0767, None),
        (-1.2524, 0.0388, (1.72342, 37.95)),  # 5
        (5.8022, d6, None),
        (0.0, 0.0426, (1.60342, 38.03)),
        (0.6065, 0.1239, (1.618, 63.33)),
        (-1.2497, 0.0028, None),
        (1.8075, 0.0603, (1.6968, 55.53)),  # 10
        (-3.858, d11, None),
        (-0.8744, 0.0299, (1.60342, 38.03)),
        (-20.801, 0.0383, None),
        (2.4173, 0.0626, (1.62041, 60.29)),
        (-2.4173, d15, None),  # 15
        (1.0715, 0.061, (1.497, 81.54)),
        (-2.5246, d17, None),
        (1.5341, 0.0854, (1.8, 29.84)),
        (-0.6905, 0.0427, (1.53172, 48.84)),
        (0.4145, 0.139, None),  # 20
        (-0.3742, 0.0285, (1.74, 28.3)),
        (0.6129, 0.1553, (1.62299, 58.16)),
        (-0.5052, d23, None),
        (0.8528, 0.0865, (1.80518, 25.42)),
        (-9.3214, 0.2907, None),  # 25
        (0.0, 0.4269, (1.5168, 64.2)),
        (0.0, d27, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
print(json.dumps(out))
