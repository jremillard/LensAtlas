# Inspection microscope for one eye with a large exit pupil, 10 times

- lens: US5191470A/magnification-10
- source: US5191470A
- example: Optical Prescription I and II, in text.md
- type: microscope system
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 10.0
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope for looking at parts from some distance, by Hughes Aircraft. An objective makes a
picture on a glass plate with a scale, and an eyepiece shows it to the eye. The bundle of light that
leaves it is 25 mm wide, so the eye can move and see around raised details. Two extra lenses in
front raise the magnification from 4 to 10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent gives lengths in inches. They were multiplied by 25.4 here.

## System

- Object at a distance of 42.0497 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -136.688576 | 2.032 | 1.84666/23.83 | SF57 |
| 2 | 112.650778 | 14.224 | 1.80318/46.38 | LASF30 |
| 3 | -49.330356 | 1.27 | air |  |
| 4 | 564.36768 | 12.7 | 1.72000/50.41 | LAK10 |
| 5 | -174.741332 | 1.27 | air |  |
| 6 | 87.389462 | 15.24 | 1.72000/50.41 | LAK10 |
| 7 | 384.127248 | 1.27 | air |  |
| 8 | 35.523932 | 25.4 | 1.62041/60.33 | SK16 |
| 9 | -188.465968 | 5.08 | 1.69895/30.07 | SF15 |
| 10 | 18.83283 | 21.59 | air |  |
| 11 | -26.05786 | 5.08 | 1.62004/36.37 | F2 |
| 12 | 51.38039 | 25.4 | 1.67790/55.20 | LAKN12 |
| 13 | -41.91 | 1.27 | air |  |
| 14 | 232.36809 | 15.24 | 1.67790/55.20 | LAKN12 |
| 15 | -112.804956 | 2.54 | air |  |
| 16 | infinity | 130.081528 | 1.57250/57.55 | BAK1 |
| 17 | infinity | 17.47901 | air |  |
| 18 | infinity | 1.016 | 1.51680/64.17 | BK7, reticle: the first picture lies on its front |
| 19 | infinity | 21.753068 | air |  |
| 20 | 232.36809 | 26.67 | 1.69895/30.07 | SF15 |
| 21 | -41.91 | 5.08 | 1.84666/23.83 | SF57 |
| 22 | 51.38039 | 36.83 | 1.74400/44.77 | LAFN2 |
| 23 | -87.389462 | 1.27 | air |  |
| 24 | 67.405758 | 22.86 | 1.74400/44.77 | LAFN2 |
| 25 | 384.127248 | 68.58 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| visual_magnification | angle under which the eye sees the object, over the angle of the object at 254 mm (10 inches) |  | 10 |  | 0.2 | printed | text |

## Printed but not compared

- Exit pupil diameter of about 1 inch at 2.7 inches behind the eyepiece.

## Notes

- Object distance: not printed. It was calculated from the place of the scale: the object is sharp
  on it.
- The patent gives glass names only. Index and Abbe number are from the Schott catalog.
- The calculated value is 10.009 times.
- Image: at infinity, for a relaxed eye. The last thickness is the distance to the eye, 2.7 inches
  in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
