"""US8917454B2/example-6: zoom lens, 5 elements, 6.64 to 18.78 mm, f/4.14 to 6.45. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (6.64, 4.14, 16.95, 7.83),
    2: (18.78, 6.45, 1.2, 18.06),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (4.6715376, 8.0379291e-04, -1.1139418e-04, 3.3636253e-04, -1.4477662e-04, 1.8157657e-05, -7.2929086e-07, 1.9179153e-07, 4.7720113e-09, -1.0247021e-08, 8.6053779e-10),
    2: (0.1205322, 1.2495915e-03, -6.2813665e-06, -3.9727116e-06, 1.9475997e-04, -9.5451205e-05, 1.6819623e-06, 3.4910952e-06, 2.2499427e-08, -5.8293729e-08, -3.1813511e-09),
    4: (-11.0000074, -3.8608946e-04, 3.7457055e-04, -3.0572366e-04, 1.5483197e-04, -3.9129332e-05, 2.0953145e-06, 4.2839891e-07, -1.6590786e-08, -6.6963293e-09, 4.9722428e-10),
    6: (-10.5953668, -3.927543e-04, 3.9985179e-03, -8.3523812e-04, -3.0997757e-05, -3.0620303e-05, 1.6852626e-05, 1.8499872e-06, -1.5692237e-06, 0.0, 0.0),
    8: (0.8855545, 2.0830315e-03, -6.2895449e-03, 2.6253374e-03, -1.7611415e-04, -1.1313965e-04, -1.012508e-05, 1.5842712e-05, -2.3763956e-07, 0.0, 0.0),
    9: (-6.5187848, 1.9320204e-03, -1.7425499e-03, 1.9359943e-03, -2.8515333e-04, -5.3864927e-05, -2.4601854e-06, -7.1467259e-06, 5.6488227e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.5754, 1.5, (1.59522, 67.7)),  # 1
        (5.6, 3.4, None),
        (12.0756, 1.8, (1.63355, 23.6)),
        (15.1651, d4, None),
        (0.0, 0.4, None),  # 5: stop
        (6.9088, 1.91, (1.59522, 67.7)),
        (-16.6941, 0.6, None),
        (47.4518, 0.8, (1.6727, 32.1)),
        (5.6, 0.5, None),
        (-30.0216, 1.2, (1.53389, 56)),  # 10
        (-6.369, d11, None),
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 5.7, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
