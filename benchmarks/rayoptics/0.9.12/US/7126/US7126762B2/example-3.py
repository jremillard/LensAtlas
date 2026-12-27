"""US7126762B2/example-3: zoom lens, 8 elements, 6.27 to 35.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16, d18; F/4 is assumed, no result depends on it
    1: (6.27, 4.0, 0.7, 20.455, 4.043, 4.516, 1.09598),
    2: (15.51, 4.0, 10.61, 6.458, 5.439, 7.208, 1.102003),
    3: (35.75, 4.0, 19.513, 1.3, 16.21, 6.278, 1.075934),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.83568e-04, 1.83304e-05, -3.13805e-07, 1.98261e-09),
    6: (0.0, -3.03719e-04, 1.89967e-05, -1.77718e-07, -4.73229e-10),
    12: (0.0, -7.36461e-04, -3.05869e-05, 5.66695e-07, -1.07953e-07),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.272, 2.65, (1.58913, 61.24)),  # 1
        (265.286, d2, None),
        (22.422, 1.0, (1.8061, 33.27)),
        (8.291, 2.975, None),
        (-106.709, 1.1, (1.66547, 55.18)),  # 5
        (8.615, 0.72, None),
        (8.956, 2.0, (1.84666, 23.78)),
        (21.731, d8, None),  # 8: stop
        (0.0, 0.81, None),
        (6.353, 1.62, (1.6968, 55.48)),  # 10
        (204.179, 1.056, None),
        (8.249, 1.71, (1.66547, 55.18)),
        (-114.594, 0.63, (1.84666, 23.78)),
        (4.824, d14, None),
        (13.117, 1.85, (1.84666, 23.78)),  # 15
        (133.708, d16, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d18, None),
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
