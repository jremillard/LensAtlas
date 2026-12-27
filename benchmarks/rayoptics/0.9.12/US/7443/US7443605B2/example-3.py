"""US7443605B2/example-3: zoom lens, 9 elements, 5.8 to 33.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19; F/4 is assumed, no result depends on it
    1: (5.8, 4.0, 0.8, 26.017, 4.709, 3.738, 1.10544),
    2: (14.02, 4.0, 11.566, 10.078, 7.095, 5.861, 1.10068),
    3: (33.82, 4.0, 20.455, 1.4, 16.361, 7.118, 1.094198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.18541e-04, 8.06184e-06, -1.07897e-07, 4.65031e-10),
    7: (0.0, -2.46203e-04, 8.939e-06, -1.10179e-07, 2.26746e-10),
    13: (0.0, -4.88653e-04, -1.47325e-05, 2.24287e-07, -2.36196e-08),
    16: (0.0, -2.55388e-05, 6.43758e-07, -2.45517e-08, 3.43076e-10),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.843, 1.0, (1.846664, 23.78)),  # 1
        (23.747, 3.0, (1.72916, 54.68)),
        (115.594, d3, None),
        (24.986, 1.0, (1.8061, 33.27)),
        (7.95, 4.5, None),  # 5
        (-54.92, 0.8, (1.665564, 54.76)),
        (11.465, 0.792, None),
        (12.402, 2.3, (1.846664, 23.78)),
        (52.581, d9, None),  # 9: stop
        (0.0, 0.9, None),  # 10
        (7.833, 1.8, (1.72916, 54.68)),
        (921.345, 1.619, None),
        (10.8, 1.9, (1.665564, 54.76)),
        (-165.351, 0.7, (1.846664, 23.78)),
        (6.287, d15, None),  # 15
        (15.403, 2.15, (1.804313, 40.87)),
        (-685.647, d17, None),
        (0.0, 2.1, (1.516798, 64.2)),
        (0.0, d19, None),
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
