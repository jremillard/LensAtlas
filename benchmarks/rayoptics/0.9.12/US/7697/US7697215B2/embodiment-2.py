"""US7697215B2/embodiment-2: zoom lens, 7 elements, 5.95 to 17.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d4, d12, d14, d16; F/4 is assumed, no result depends on it
    1: (5.95, 4.0, 14.012, 4.134, 3.573, 1.120747),
    2: (10.04, 4.0, 6.724, 10.332, 2.13, 1.11528),
    3: (17.35, 4.0, 1.372, 18.007, 1.452, 1.095083),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.330774, -2.62911e-04, -7.62645e-06, 9.85542e-08, -1.10157e-08),
    6: (-0.426592, 6.37515e-06, -9.09813e-06, 1.63787e-06, -8.66525e-08),
    13: (0.0, -2.18482e-04, 3.25922e-05, -2.31617e-06, 6.00396e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.71, 1.3, (1.8047, 40.97)),  # 1
        (5.082, 1.7, None),
        (8.639, 1.35, (1.84666, 23.78)),
        (21.603, d4, None),  # 4: stop
        (0.0, 0.9, None),  # 5
        (4.908, 1.35, (1.80431, 40.87)),
        (37.616, 0.3, None),
        (17.169, 0.9, (1.6968, 55.48)),
        (-259.359, 0.4, (1.80518, 25.46)),
        (4.023, 0.491, None),  # 10
        (18.361, 1.2, (1.72916, 54.66)),
        (-22.195, d12, None),
        (15.375, 1.5, (1.60602, 57.44)),
        (-92.171, d14, None),
        (0.0, 1.7, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
