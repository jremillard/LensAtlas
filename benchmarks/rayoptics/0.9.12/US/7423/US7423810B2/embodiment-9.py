"""US7423810B2/embodiment-9: zoom lens, 10 elements, 5.74 to 32.95 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d3, d11, d17, d19, d21; F/4 is assumed, no result depends on it
    1: (5.74, 4.0, 0.8, 22.523, 4.084, 5.247, 1.10991),
    2: (13.76, 4.0, 10.5, 13.899, 14.809, 3.128, 1.040884),
    3: (32.95, 4.0, 13.956, 1.4, 28.879, 1.572, 1.118901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -5.08e-05, 9.81e-07, -4.41e-08, 6.96e-10),
    15: (0.0, -4.05e-04, 1.04e-05, -3.41e-06, 1.69e-07),
    18: (0.0, 5.27e-05, 7.1e-06, -4.43e-07, 1.03e-08),
}  # fmt: skip


def rows(d3, d11, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.086, 1.0, (1.84666, 23.8)),  # 1
        (24.017, 3.874, (1.72916, 54.7)),
        (1954.763, d3, None),
        (74.915, 1.0, (1.834, 37.3)),
        (8.337, 3.931, None),  # 5
        (-47.553, 11.0, (1.58913, 61.3)),
        (-58.305, 0.0, None),
        (-58.305, 0.8, (1.8047, 41)),
        (23.245, 0.792, None),
        (27.601, 2.3, (1.84666, 23.8)),  # 10
        (-54.051, d11, None),  # 11: stop
        (0.0, 0.9, None),
        (7.671, 1.8, (1.72916, 54.7)),
        (43.205, 1.619, None),
        (8.099, 1.9, (1.66547, 55.2)),  # 15
        (35.395, 0.7, (1.84666, 23.8)),
        (4.894, d17, None),
        (10.112, 1.791, (1.66547, 55.2)),
        (118.498, d19, None),
        (0.0, 2.1, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
