"""US3942876A/table-4: telephoto lens, 6 elements, 200 mm, f/3.0. RayOptics 0.9.12."""

import json

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.parax.thirdorder import compute_third_order
from rayoptics.raytr.analyses import eval_wavefront

WAVELENGTH = 587.5618  # nm
STOP = 7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (56.828, 12, (1.56873, 63.1)),
    (3586.0, 0.5, None),
    (62.384, 11.3, (1.5168, 64.2)),
    (428.03, 5.46, None),
    (-254.83, 4.13, (1.80518, 25.5)),
    (64.06, 14.605, None),
    (0.0, 14.605, None),  # stop
    (-1567.0, 5.61, (1.80518, 25.5)),
    (-54.7, 5.24, None),
    (-38.14, 1.85, (1.7127, 43.3)),
    (-157.93, None, None),  # 11: changes when focusing
    (71.98, 2, (1.57957, 53.7)),
    (47.56, None, None),
]


def build(rows, stop, epd, object_distance=1e10, object_height=0.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    if object_height:
        key, flds = ["object", "height"], [0.0, object_height]
        osp["fov"] = FieldSpec(osp, key=key, value=object_height, flds=flds)
    else:
        osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
    opm.update_model()
    return opm


def focused(focus_space, image_distance):
    rows = list(ROWS)
    rows[10] = (rows[10][0], focus_space, None)
    rows[12] = (rows[12][0], image_distance, None)
    return rows


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(focused(3.2, 77.5), STOP, 200 / 3.0)
out = {"f": first_order(lens).efl, "bf": first_order(lens).bfl}
corrector = build([ROWS[-2], (ROWS[-1][0], 0.0, None)], 1, 1.0)
out["f_corrector"] = first_order(corrector).efl

# The position of the video. The stop has a radius of 18.3: find the entrance pupil that fills it.
rows = focused(13.9336, 64.1)
at_stop = build(rows, STOP, 1.0, 2372.0)["analysis_results"]["parax_data"].ax_ray[STOP][0]
epd = 18.3 / abs(at_stop)
lens = build(rows, STOP, epd, 2372.0, 258.072)
out["f_video"] = first_order(lens).efl
out["epd_video"] = 2 * first_order(lens).enp_radius

# The object point is above the axis, so the image height is negative. That turns S2 and S5.
SIGNS = (1, -1, 1, 1, -1)
table = compute_third_order(lens)
for number in [*range(1, len(ROWS) + 1), "sum"]:
    if number != STOP:
        for k, sign in enumerate(SIGNS):
            out[f"S{k + 1}_{number}"] = sign * float(table.loc[str(number)].iloc[k])

axis = lens["optical_spec"]["fov"].fields[0]
grid = eval_wavefront(lens, axis, WAVELENGTH, 0.0, num_rays=65, check_apertures=False)
x, y, waves = (np.array(grid[..., k], dtype=float) for k in range(3))
waves = waves[np.isfinite(waves) & (np.hypot(x, y) <= 1 + 1e-9)]
out["wavefront_pv"] = float(np.ptp(waves))
out["wavefront_rms"] = float(waves.std())
print(json.dumps(out))
