"""US20100220400A1/example-1: zoom lens, 17 elements, 24.7 to 116.39 mm, f/4.12 to 4.14. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d13, d21, d26, d31
    1: (24.7, 4.12, 2.899, 24.017, 1.779, 8.342, 38.496),
    2: (45.75, 4.13, 17.248, 11.369, 5.564, 4.578, 48.783),
    3: (116.39, 4.14, 44.501, 1.199, 8.842, 1.3, 64.317),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, 1.3187e-05, -3.1049e-08, 4.7444e-11, -3.4386e-14),
    13: (0.0, -9.2669e-07, -2.1215e-08, 8.5264e-12, -8.7463e-14),
    27: (-31.0, -7.1222e-06, -3.5524e-09, 4.1974e-11, -1.1273e-13),
}  # fmt: skip


def rows(d5, d13, d21, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (207.801, 2.0, (1.84666, 23.77)),  # 1
        (84.2787, 7.595, (1.593189, 67.87)),
        (-1502.58, 0.1, None),
        (57.9483, 5.6, (1.755, 52.29)),
        (142.1986, d5, None),  # 5
        (1030.3484, 1.2, (1.816, 46.63)),
        (15.8302, 8.018, None),
        (-31.9349, 1.0, (1.795, 45.3)),
        (-78.0281, 0.1, None),
        (60.0996, 4.2, (1.84666, 23.77)),  # 10
        (-33.408, 0.537, None),
        (-28.426, 1.0, (1.8061, 40.94)),
        (1638.3373, d13, None),
        (51.628, 2.6, (1.755, 52.29)),
        (-725.4606, 1.4, None),  # 15
        (0.0, 0.5, None),  # 16: stop
        (30.6214, 3.0, (1.84666, 23.77)),
        (17.0593, 6.6, (1.48749, 70.45)),
        (-88.049, 0.1, None),
        (42.1543, 3.4, (1.593189, 67.87)),  # 20
        (-433.2258, d21, None),
        (-54.3056, 3.5, (1.85026, 32.35)),
        (-17.0745, 1.0, (1.755, 52.29)),
        (85.6576, 3.0, None),
        (-54.2304, 1.0, (1.713, 53.89)),  # 25
        (-943.5177, d26, None),
        (88.1343, 5.734, (1.58913, 61.18)),
        (-24.2775, 0.1, None),
        (-207.7437, 6.509, (1.48749, 70.45)),
        (-19.8055, 1.0, (1.85026, 32.35)),  # 30
        (-73.88, d31, None),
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
